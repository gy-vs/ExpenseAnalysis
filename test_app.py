#!/usr/bin/env python3
"""
简单的测试脚本，验证数据处理功能
"""
import pandas as pd
import os

def test_sample_data():
    """测试示例数据加载和基本功能"""
    print("=== 测试示例数据 ===")
    
    # 检查文件是否存在
    assert os.path.exists('sample_data.csv'), "sample_data.csv 文件不存在"
    
    # 加载数据
    df = pd.read_csv('sample_data.csv')
    print(f"✓ 成功加载 {len(df)} 条记录")
    
    # 检查字段
    expected_columns = ['日期', '分类', '金额', '备注']
    assert all(col in df.columns for col in expected_columns), "缺少必要字段"
    print(f"✓ 字段检查通过: {list(df.columns)}")
    
    # 处理日期
    df['日期'] = pd.to_datetime(df['日期'])
    df['年份'] = df['日期'].dt.year
    df['月份'] = df['日期'].dt.month
    
    # 检查数据分布
    years = sorted(df['年份'].unique())
    months = sorted(df['月份'].unique())
    print(f"✓ 包含年份: {years}")
    print(f"✓ 包含月份: {months}")
    
    # 检查分类数量
    categories = df['分类'].unique()
    print(f"✓ 包含分类: {sorted(categories)}")
    assert len(categories) >= 5, "分类数量不足5个"
    
    # 计算指标
    total_expense = df['金额'].sum()
    daily_avg = df['金额'].mean()
    max_expense = df['金额'].max()
    
    print(f"\n=== 整体统计 ===")
    print(f"总支出: ¥{total_expense:,.2f}")
    print(f"日均支出: ¥{daily_avg:,.2f}")
    print(f"最大单笔支出: ¥{max_expense:,.2f}")
    
    # 按月份筛选测试
    test_year = years[-1]
    test_month = months[-1]
    filtered_df = df[(df['年份'] == test_year) & (df['月份'] == test_month)]
    
    print(f"\n=== 测试 {test_year}年{test_month}月数据 ===")
    print(f"记录数: {len(filtered_df)}")
    if not filtered_df.empty:
        month_total = filtered_df['金额'].sum()
        month_avg = filtered_df['金额'].mean()
        month_max = filtered_df['金额'].max()
        max_row = filtered_df.loc[filtered_df['金额'].idxmax()]
        
        print(f"本月总支出: ¥{month_total:,.2f}")
        print(f"本月日均: ¥{month_avg:,.2f}")
        print(f"本月最大: ¥{month_max:,.2f} (备注: {max_row['备注']})")
        
        # 分类汇总测试
        category_expense = filtered_df.groupby('分类')['金额'].sum().reset_index()
        print(f"\n✓ 本月分类汇总:")
        for _, row in category_expense.iterrows():
            print(f"  {row['分类']}: ¥{row['金额']:,.2f}")
    
    print("\n✅ 所有测试通过!")
    return True

if __name__ == "__main__":
    try:
        test_sample_data()
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        exit(1)
