import flet as ft
import json
import os
from datetime import datetime

DATA_FILE = "emotions.json"

# 加载历史数据
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# 保存数据
def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# 简单的情绪分析
def analyze_emotion(text):
    text = text.lower()
    keywords = {
        "开心": ["开心", "快乐", "高兴", "爽", "棒", "好", "幸福", "开心"],
        "难过": ["难过", "伤心", "哭", "难过", "失落", "沮丧", "郁闷"],
        "生气": ["生气", "愤怒", "气", "烦", "不爽", "讨厌"],
        "焦虑": ["焦虑", "担心", "紧张", "慌", "怕", "不安"],
        "平静": ["平静", "放松", "舒服", "宁静", "安心"]
    }
    
    for emotion, words in keywords.items():
        for word in words:
            if word in text:
                return emotion
    return "平静"

def main(page: ft.Page):
    page.title = "🌳 情绪树"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20
    
    # 数据
    emotions_data = load_data()
    
    # 输入框
    text_input = ft.TextField(
        label="今天心情怎么样？",
        multiline=True,
        height=120,
        hint_text="写几句话记录今天的心情..."
    )
    
    # 状态显示
    status_text = ft.Text("", size=14, color=ft.colors.GREEN)
    
    # 历史记录容器
    history_container = ft.Column(scroll="auto", spacing=10)
    
    def update_history():
        history_container.controls.clear()
        for item in reversed(emotions_data[-10:]):  # 最近10条
            history_container.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Text(f"🌤️ {item['date']}", size=12, color=ft.colors.GREY_400),
                        ft.Text(item['text'], size=14),
                        ft.Text(f"标签: {item['emotion']}", size=12, color=ft.colors.BLUE_200),
                    ]),
                    padding=10,
                    bgcolor=ft.colors.BLACK12,
                    border_radius=10
                )
            )
        page.update()
    
    def submit_click(e):
        if not text_input.value.strip():
            return
        
        emotion = analyze_emotion(text_input.value)
        new_item = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "text": text_input.value,
            "emotion": emotion
        }
        emotions_data.append(new_item)
        save_data(emotions_data)
        
        status_text.value = f"✅ 已保存！情绪标签: {emotion}"
        text_input.value = ""
        update_history()
        page.update()
    
    # 刷新按钮
    refresh_btn = ft.ElevatedButton("🔄 刷新历史", on_click=lambda e: (update_history(), page.update()))
    
    # 标题
    page.add(
        ft.Text("🌳 情绪树", size=30, weight="bold"),
        ft.Text("记录你的每一次心跳", size=14, color=ft.colors.GREY_400),
        ft.Divider(),
        text_input,
        ft.Row([ft.ElevatedButton("说出心里话", on_click=submit_click)], alignment="start"),
        status_text,
        ft.Divider(),
        ft.Text("📊 最近记录", size=18, weight="bold"),
        history_container,
        refresh_btn
    )
    
    # 初始化历史
    update_history()

if __name__ == "__main__":
    ft.app(target=main)