import streamlit as st

# 設定網頁標題與圖示
st.set_page_config(page_title="交易風險計算器", page_icon="📈")

st.title("📊 交易風險計算器")
st.markdown("---")

# 使用兩欄佈局，讓介面在手機上更整齊
col1, col2 = st.columns(2)

with col1:
    total_balance = st.number_input("總資金 (Total Balance)", value=1000.0, step=100.0)
    risk_rate = st.number_input("風險百分比 (Risk %)", value=5.0, step=0.5)

with col2:
    entry_p = st.number_input("開倉價 (Entry Price)", value=1.0, format="%.5f", step=0.1)
    stop_loss_p = st.number_input("止損價 (Stop Loss)", value=0.95, format="%.5f", step=0.1)

leverage = st.number_input("槓桿倍數 (Leverage)", value=1.0, step=1.0)

st.markdown("---")

# 計算邏輯
if st.button("🚀 開始計算", use_container_width=True):
    max_loss_value = total_balance * (risk_rate / 100)
    price_diff = abs(entry_p - stop_loss_p)

    if price_diff == 0:
        st.error("❌ 錯誤：開倉價與止損價不能相同")
    else:
        # 公式：(最大虧損值 * 開倉價) / (價差 * 槓桿)
        position_size = (max_loss_value * entry_p) / (price_diff * leverage)

        # 顯示結果卡片
        st.success(f"### 建議投入資金：**{position_size:.2f}**")

        st.metric(label="預計最大虧損金額", value=f"{max_loss_value:.2f}", delta=f"-{risk_rate}%",
                  delta_color="inverse")

st.caption("提示：計算結果已保留小數點後兩位。")