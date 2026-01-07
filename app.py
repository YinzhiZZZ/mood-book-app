import streamlit as st
import random
st.set_page_config(page_icon="📘",page_title="你的情绪书单")
st.title("📕告诉我 你的心情吧")
st.caption("写一句你现在的状态，我会给你一本适合当下的书。")


mood_keywords = {
    "焦虑": ["焦虑", "睡不着", "慌", "来不及", "紧张"],
    "迷茫": ["迷茫", "不知道", "选择", "方向", "不确定"],
    "压力大": ["压力", "崩溃", "顶不住", "太累", "加班"],
    "情绪低落": ["难过", "抑郁", "哭", "失落", "无力"],
    "没动力": ["没动力", "拖延", "摆烂", "不想动", "懒"]
}

books = {
    "焦虑": [
        ("也许你该慢慢来", "当你被“来不及”追着跑时，它会帮你把节奏拉回到自己身上。"),
        ("当下的力量", "把注意力从未来的担心收回到此刻。")
    ],
    "迷茫": [
        ("被讨厌的勇气", "当你不知道该怎么选时，它会帮你重建“我想要什么”。"),
        ("少有人走的路", "适合在十字路口整理内心秩序。")
    ],
    "压力大": [
        ("也许你该停一停", "压力不等于你不行，只是你需要恢复。"),
        ("自控力", "用更可持续的方法管理生活节奏。")
    ],
    "情绪低落": [
        ("活出生命的意义", "低谷期读它，会重新看见“为什么要坚持”。"),
        ("情绪急救", "给情绪一个可操作的修复方法。")
    ],
    "没动力": [
        ("原子习惯", "从最小行动开始，把动力“做”出来。"),
        ("微习惯", "非常适合状态差但想改变的时候。")
    ]
}

def detect_mood(text: str) -> str:
    text = text.strip()
    scores = {m: 0 for m in mood_keywords}
    for mood, kws in mood_keywords.items():
        for kw in kws:
            if kw in text:
                scores[mood]+=1
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "迷茫"

text = st.text_area("你现在的状态/心情（写一句就行）", height=120, placeholder="例如：我今晚又睡不着，脑子停不下来...")

if st.button("为我推荐", type="primary"):
    if not text.strip():
        st.warning("先写一句你的状态，我才能更准～")
    else:
        mood = detect_mood(text)
        title, reason = random.choice(books[mood])
        st.subheader(f"我知道你**{mood}**")
        st.markdown(f"📖 《{title}》")
        st.write(f"“{reason}”")
        st.caption("想更准：加上“发生了什么 + 你最担心什么 + 你希望得到什么”。")