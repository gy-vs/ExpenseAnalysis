import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

st.set_page_config(page_title="个人支出分析仪表盘", layout="wide", page_icon="💰")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&display=swap');
    
    * {
        font-family: 'Noto Sans SC', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 2rem;
    }
    
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 100%;
    }
    
    h1 {
        color: #ffffff;
        font-weight: 700;
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    h2, h3 {
        color: #2c3e50;
        font-weight: 600;
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2c3e50 0%, #1a252f 100%);
        box-shadow: 5px 0 20px rgba(0,0,0,0.3);
    }
    
    [data-testid="stSidebar"] > div:first-child {
        background: transparent;
    }
    
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] label {
        color: #ffffff !important;
    }
    
    [data-testid="stMetricValue"] {
        font-size: 2.2rem;
        font-weight: 700;
        color: #667eea;
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 1.1rem;
        font-weight: 500;
        color: #576574;
    }
    
    [data-testid="stMetricDelta"] {
        font-size: 0.95rem;
        color: #2ecc71;
        font-weight: 500;
    }
    
    div[data-testid="stHorizontalBlock"] > div {
        background: white;
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
        margin: 0.5rem;
    }
    
    div[data-testid="stHorizontalBlock"] > div:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0,0,0,0.15);
    }
    
    [data-testid="stPlotlyChart"] {
        background: white;
        border-radius: 20px;
        padding: 1rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    }
    
    [data-testid="stDataFrame"] {
        background: white;
        border-radius: 20px;
        padding: 1rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.5rem;
        font-weight: 500;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
    }
    
    .stSelectbox > div > div {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        background: white;
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:hover {
        border-color: #667eea;
    }
    
    .stTextInput > div > div {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
    }
    
    .stFileUploader > div {
        border-radius: 10px;
        border: 2px dashed #667eea;
        background: rgba(102, 126, 234, 0.05);
    }
    
    .stAlert {
        border-radius: 15px;
        border: none;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .stInfo {
        background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
        color: white;
    }
    
    .stSuccess {
        background: linear-gradient(135deg, #55efc4 0%, #00b894 100%);
        color: white;
    }
    
    .stWarning {
        background: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%);
        color: #2d3436;
    }
    
    .stCaption {
        text-align: center;
        padding: 1rem;
        color: #636e72;
        font-size: 0.9rem;
    }
    
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, transparent);
        margin: 2rem 0;
    }
    
    [data-testid="stDataFrame"] th {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
        font-weight: 600;
    }
    
    [data-testid="stDataFrame"] tr:nth-child(even) {
        background: rgba(102, 126, 234, 0.05);
    }
    
    [data-testid="stDataFrame"] tr:hover {
        background: rgba(102, 126, 234, 0.1);
    }
    
    .stSubheader {
        padding: 0.8rem 1.2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
        border-radius: 15px;
        display: inline-block;
        margin-bottom: 1rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_sample_data():
    return pd.read_csv("sample_data.csv")

@st.cache_data
def process_data(df):
    df = df.copy()
    date_series = pd.to_datetime(df["日期"], errors="coerce")
    df = df.assign(日期=date_series)
    df = df.dropna(subset=["日期"])
    df = df.assign(月份=df["日期"].dt.to_period("M").astype(str))
    amount_series = pd.to_numeric(df["金额"], errors="coerce")
    df = df.assign(金额=amount_series)
    df = df.dropna(subset=["金额"])
    return df

def main():
    st.title("💰 个人支出分析仪表盘")
    st.markdown("---")

    with st.sidebar:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 15px; margin-bottom: 1.5rem; box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);">
            <h2 style="color: white; margin: 0; text-align: center; font-size: 1.3rem;">📁 数据上传</h2>
        </div>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader("上传 CSV 文件", type=["csv"], help="字段：日期, 分类, 金额, 备注")
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 15px; margin: 1.5rem 0; box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);">
            <h2 style="color: white; margin: 0; text-align: center; font-size: 1.3rem;">📅 月份选择</h2>
        </div>
        """, unsafe_allow_html=True)
        
        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            df = process_data(df)
            st.success("文件上传成功！")
        else:
            df = load_sample_data()
            df = process_data(df)
            st.info("使用示例数据")
        
        months = sorted(df["月份"].unique(), reverse=True)
        selected_month = st.selectbox("选择月份", months, index=0)
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 15px; margin: 1.5rem 0; box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);">
            <h2 style="color: white; margin: 0; text-align: center; font-size: 1.3rem;">📊 数据概览</h2>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin-bottom: 0.5rem; backdrop-filter: blur(10px);">
            <p style="color: white; margin: 0; font-size: 1rem;">📝 总记录数：<strong>{len(df)}</strong> 条</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; backdrop-filter: blur(10px);">
            <p style="color: white; margin: 0; font-size: 1rem;">💰 总支出：<strong>¥{df['金额'].sum():.2f}</strong></p>
        </div>
        """, unsafe_allow_html=True)

    month_data = df[df["月份"] == selected_month].copy()
    
    if len(month_data) == 0:
        st.warning(f"{selected_month} 暂无数据")
        return

    total_expense = month_data["金额"].sum()
    days_in_month = month_data["日期"].dt.days_in_month.iloc[0]
    daily_avg = total_expense / days_in_month
    max_expense = month_data.loc[month_data["金额"].idxmax()]
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 20px; box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4); transition: all 0.3s ease; height: 100%;">
            <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                <span style="font-size: 2.5rem; margin-right: 1rem;">📈</span>
                <h3 style="color: white; margin: 0; font-size: 1.2rem; font-weight: 500;">本月总支出</h3>
            </div>
            <div style="color: white; font-size: 2.8rem; font-weight: 700; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);">
                ¥{total_expense:.2f}
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 2rem; border-radius: 20px; box-shadow: 0 15px 35px rgba(245, 87, 108, 0.4); transition: all 0.3s ease; height: 100%;">
            <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                <span style="font-size: 2.5rem; margin-right: 1rem;">📅</span>
                <h3 style="color: white; margin: 0; font-size: 1.2rem; font-weight: 500;">日均支出</h3>
            </div>
            <div style="color: white; font-size: 2.8rem; font-weight: 700; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);">
                ¥{daily_avg:.2f}
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        max_note = max_expense["备注"][:20] + "..." if len(max_expense["备注"]) > 20 else max_expense["备注"]
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); padding: 2rem; border-radius: 20px; box-shadow: 0 15px 35px rgba(79, 172, 254, 0.4); transition: all 0.3s ease; height: 100%;">
            <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                <span style="font-size: 2.5rem; margin-right: 1rem;">💸</span>
                <h3 style="color: white; margin: 0; font-size: 1.2rem; font-weight: 500;">最大单笔支出</h3>
            </div>
            <div style="color: white; font-size: 2.8rem; font-weight: 700; text-shadow: 2px 2px 4px rgba(0,0,0,0.2);">
                ¥{max_expense['金额']:.2f}
            </div>
            <div style="color: rgba(255,255,255,0.9); font-size: 1rem; margin-top: 0.5rem; font-style: italic;">
                {max_note}
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col_pie, col_line = st.columns(2)
    
    with col_pie:
        st.markdown("""
        <div style="background: white; padding: 1.5rem; border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); margin-bottom: 1rem;">
            <h3 style="color: #2c3e50; margin: 0 0 1rem 0; font-size: 1.4rem; display: flex; align-items: center;">
                <span style="font-size: 1.8rem; margin-right: 0.8rem;">🍕</span>
                分类支出占比
            </h3>
        </div>
        """, unsafe_allow_html=True)
        
        category_summary = month_data.groupby("分类")["金额"].sum().reset_index()
        fig_pie = px.pie(
            category_summary,
            values="金额",
            names="分类",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_traces(
            textposition="inside", 
            textinfo="percent+label",
            textfont=dict(size=14, color="white"),
            marker=dict(line=dict(color="white", width=2))
        )
        fig_pie.update_layout(
            showlegend=False, 
            height=400,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=30, b=0),
            font=dict(family="Noto Sans SC", size=12)
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col_line:
        st.markdown("""
        <div style="background: white; padding: 1.5rem; border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); margin-bottom: 1rem;">
            <h3 style="color: #2c3e50; margin: 0 0 1rem 0; font-size: 1.4rem; display: flex; align-items: center;">
                <span style="font-size: 1.8rem; margin-right: 0.8rem;">📈</span>
                每日支出趋势
            </h3>
        </div>
        """, unsafe_allow_html=True)
        
        daily_summary = month_data.groupby(month_data["日期"].dt.date)["金额"].sum().reset_index()
        daily_summary.columns = ["日期", "金额"]
        daily_summary["日期"] = pd.to_datetime(daily_summary["日期"])
        
        fig_line = px.line(
            daily_summary,
            x="日期",
            y="金额",
            markers=True,
            line_shape="spline"
        )
        fig_line.update_layout(
            xaxis_title="日期",
            yaxis_title="支出金额 (¥)",
            height=400,
            hovermode="x unified",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=30, b=0),
            font=dict(family="Noto Sans SC", size=12),
            xaxis=dict(
                showgrid=True,
                gridcolor='rgba(0,0,0,0.1)',
                title_font=dict(size=14),
                tickfont=dict(size=11)
            ),
            yaxis=dict(
                showgrid=True,
                gridcolor='rgba(0,0,0,0.1)',
                title_font=dict(size=14),
                tickfont=dict(size=11)
            )
        )
        fig_line.update_traces(
            line_color="#FF6B6B", 
            marker=dict(size=8, color="#FF6B6B", line=dict(color="white", width=2)),
            fill='tozeroy',
            fillcolor='rgba(255, 107, 107, 0.1)'
        )
        st.plotly_chart(fig_line, use_container_width=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div style="background: white; padding: 1.5rem; border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); margin-bottom: 1rem;">
        <h3 style="color: #2c3e50; margin: 0 0 1rem 0; font-size: 1.4rem; display: flex; align-items: center;">
            <span style="font-size: 1.8rem; margin-right: 0.8rem;">📋</span>
            支出明细
        </h3>
    </div>
    """, unsafe_allow_html=True)
    
    categories = ["全部分类"] + sorted(month_data["分类"].unique().tolist())
    selected_category = st.selectbox("按分类筛选", categories)
    
    if selected_category != "全部分类":
        display_data = month_data[month_data["分类"] == selected_category]
    else:
        display_data = month_data
    
    display_table = display_data[["日期", "分类", "金额", "备注"]].copy()
    display_table["日期"] = display_table["日期"].dt.strftime("%Y-%m-%d")
    display_table = display_table.sort_values("日期", ascending=False).reset_index(drop=True)
    
    st.dataframe(
        display_table,
        column_config={
            "日期": st.column_config.TextColumn("日期"),
            "分类": st.column_config.TextColumn("分类"),
            "金额": st.column_config.NumberColumn("金额", format="¥%.2f"),
            "备注": st.column_config.TextColumn("备注")
        },
        use_container_width=True,
        height=400
    )
    
    st.markdown("---")
    st.caption(f"数据更新时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()
