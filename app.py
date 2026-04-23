import streamlit as st
import random

st.title("🎲 梅花易数选号工具（中文版本）")

data = {
    "木":[3,8,13,18,23,28,33],
    "金":[4,9,14,19,24,29,34],
    "土":[5,10,15,20,25,30,35],
    "火":[2,7,12,17,22,27,32],
    "水":[1,6,11,16,21,26,31]
}

def gen():
    pool = []
    for v in data.values():
        pool += v
    return sorted(random.sample(pool,5))

if st.button("🎯 生成号码"):
    st.write(gen())

if st.button("📊 再生成5组"):
    for i in range(5):
        st.write(gen())
