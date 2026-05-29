import streamlit as st

# 1. 초기 상태 설정 (잔액 및 재고)
if 'balance' not in st.session_state:
    st.session_state.balance = 1000  # 기본 잔액 1000원
if 'inventory' not in st.session_state:
    st.session_state.inventory = {
        "콜라": {"price": 1200, "stock": 5},
        "사이다": {"price": 1000, "stock": 3},
        "생수": {"price": 800, "stock": 10},
        "커피": {"price": 1500, "stock": 2}
    }

st.title("🥤 파이썬 자판기")

# 2. 잔액 표시 및 충전
st.sidebar.header(f"현재 잔액: {st.session_state.balance}원")
deposit = st.sidebar.number_input("금액 충전 (원)", min_value=100, step=100)
if st.sidebar.button("충전하기"):
    st.session_state.balance += deposit
    st.rerun()

# 3. 상품 진열 및 구매 로직
st.subheader("상품을 선택하세요")
cols = st.columns(len(st.session_state.inventory))

for i, (item, info) in enumerate(st.session_state.inventory.items()):
    with cols[i]:
        st.write(f"**{item}**")
        st.write(f"{info['price']}원")
        st.write(f"재고: {info['stock']}개")
        
        if st.button(f"{item} 구매", key=item):
            if info['stock'] <= 0:
                st.error("재고가 부족합니다!")
            elif st.session_state.balance < info['price']:
                st.error("잔액이 부족합니다!")
            else:
                st.session_state.balance -= info['price']
                st.session_state.inventory[item]['stock'] -= 1
                st.success(f"{item} 구매 완료!")
                st.rerun()