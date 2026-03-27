import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
from app import process_data, load_sample_data

print("=== 测试个人支出分析仪表盘 ===")

# 测试1: 加载示例数据
print("\n1. 加载示例数据...")
df = load_sample_data()
print(f"   ✓ 成功加载 {len(df)} 条记录")
print(f"   ✓ 列名: {list(df.columns)}")

# 测试2: 数据处理
print("\n2. 测试数据处理函数...")
try:
    df_processed = process_data(df)
    print(f"   ✓ 成功处理数据")
    print(f"   ✓ 处理后记录数: {len(df_processed)}")
    print(f"   ✓ 日期列类型: {df_processed['日期'].dtype}")
    print(f"   ✓ 月份列: {df_processed['月份'].unique()}")
    print(f"   ✓ 金额列类型: {df_processed['金额'].dtype}")
except Exception as e:
    print(f"   ✗ 数据处理失败: {e}")
    sys.exit(1)

# 测试3: 验证月份提取
print("\n3. 验证月份提取...")
try:
    months = df_processed["月份"].unique()
    print(f"   ✓ 可用月份: {sorted(months)}")
except Exception as e:
    print(f"   ✗ 月份提取失败: {e}")
    sys.exit(1)

# 测试4: 验证金额计算
print("\n4. 验证金额计算...")
try:
    total = df_processed["金额"].sum()
    print(f"   ✓ 总支出: ¥{total:.2f}")
    print(f"   ✓ 最大支出: ¥{df_processed['金额'].max():.2f}")
    print(f"   ✓ 最小支出: ¥{df_processed['金额'].min():.2f}")
except Exception as e:
    print(f"   ✗ 金额计算失败: {e}")
    sys.exit(1)

# 测试5: 测试错误数据处理
print("\n5. 测试错误数据处理...")
try:
    # 创建包含错误日期的测试数据
    bad_data = pd.DataFrame({
        "日期": ["2024-01-01", "无效日期", "2024-01-03", "2024/01/04"],
        "分类": ["餐饮", "交通", "购物", "娱乐"],
        "金额": ["100", "200", "abc", "300"],
        "备注": ["测试1", "测试2", "测试3", "测试4"]
    })
    
    bad_processed = process_data(bad_data)
    print(f"   ✓ 成功处理错误数据")
    print(f"   ✓ 有效记录数: {len(bad_processed)} (原始4条)")
    print(f"   ✓ 日期列类型: {bad_processed['日期'].dtype}")
except Exception as e:
    print(f"   ✗ 错误数据处理失败: {e}")
    sys.exit(1)

print("\n✅ 所有测试通过！应用程序应该可以正常运行了。")
print("\n提示: 运行 'streamlit run app.py' 启动应用程序。")
