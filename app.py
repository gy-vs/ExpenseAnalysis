import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os

# 设置页面配置
st.set_page_config(
    page_title="个人支出分析仪表盘",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 应用标题
st.title("💰 个人支出分析仪表盘")

# 加载数据函数
@st.cache_data
def load_data(file_path=None):
    if file_path is not None:
        df = pd.read_csv(file_path)
    else:
        # 使用内置示例数据
        df = pd.read_csv('sample_data.csv')
    
    # 处理日期格式
    df['日期'] = pd.to_datetime(df['日期'])
    df['年份'] = df['日期'].dt.year
    df['月份'] = df['日期'].dt.month
    df['日期_字符串'] = df['日期'].dt.strftime('%Y-%m-%d')
    
    return df

# 侧边栏
st.sidebar.header("📂 数据与筛选")

# 文件上传
uploaded_file = st.sidebar.file_uploader("上传 CSV 文件", type=['csv'])

# 加载数据
if uploaded_file is not None:
    df = load_data(uploaded_file)
    st.sidebar.success("✅ 数据上传成功！")
else:
    df = load_data()
    st.sidebar.info("📊 使用内置示例数据")

# 月份选择器
years = sorted(df['年份'].unique())
months = sorted(df['月份'].unique())

selected_year = st.sidebar.selectbox("选择年份", years, index=len(years)-1)
selected_month = st.sidebar.selectbox("选择月份", months, index=len(months)-1)

# 筛选数据
filtered_df = df[(df['年份'] == selected_year) & (df['月份'] == selected_month)].copy()

# 主内容区域
if not filtered_df.empty:
    # 顶部指标区域
    st.subheader("📈 本月关键指标")
    
    # 计算指标
    total_expense = filtered_df['金额'].sum()
    daily_avg = filtered_df['金额'].mean()
    max_expense_row = filtered_df.loc[filtered_df['金额'].idxmax()]
    max_expense = max_expense_row['金额']
    max_expense_note = max_expense_row['备注']
    
    # 创建三列布局
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="本月总支出",
            value=f"¥ {total_expense:,.2f}",
            delta=None
        )
    
    with col2:
        st.metric(
            label="日均支出",
            value=f"¥ {daily_avg:,.2f}",
            delta=None
        )
    
    with col3:
        st.metric(
            label="最大单笔支出",
            value=f"¥ {max_expense:,.2f}",
            delta=f"备注: {max_expense_note}"
        )
    
    # 图表区域
    st.subheader("📊 支出分析图表")
    
    # 创建两列布局
    col4, col5 = st.columns(2)
    
    # 饼图：按分类汇总的支出
    with col4:
        category_expense = filtered_df.groupby('分类')['金额'].sum().reset_index()
        fig_pie = px.pie(
            category_expense,
            values='金额',
            names='分类',
            title='按分类支出分布',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)
    
    # 折线图：每日支出趋势
    with col5:
        daily_expense = filtered_df.groupby('日期_字符串')['金额'].sum().reset_index()
        fig_line = px.line(
            daily_expense,
            x='日期_字符串',
            y='金额',
            title='每日支出趋势',
            labels={'日期_字符串': '日期', '金额': '支出金额 (元)'},
            markers=True,
            line_shape='spline'
        )
        fig_line.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig_line, use_container_width=True)
    
    # 底部明细表格
    st.subheader("📋 支出明细")
    
    # 分类筛选
    categories = ['全部'] + sorted(filtered_df['分类'].unique().tolist())
    selected_category = st.selectbox("按分类筛选", categories)
    
    # 应用分类筛选
    if selected_category != '全部':
        table_df = filtered_df[filtered_df['分类'] == selected_category]
    else:
        table_df = filtered_df
    
    # 显示表格
    table_display = table_df[['日期_字符串', '分类', '金额', '备注']].copy()
    table_display.columns = ['日期', '分类', '金额（元）', '备注']
    st.dataframe(
        table_display,
        use_container_width=True,
        hide_index=True
    )
    
    # 统计信息
    st.info(f"📝 共显示 {len(table_display)} 条记录")
    
else:
    st.warning(f"⚠️ {selected_year}年{selected_month}月暂无数据")

# 页脚
st.markdown("---")
st.markdown("💡 提示：上传自己的 CSV 文件可以查看个人支出分析")
