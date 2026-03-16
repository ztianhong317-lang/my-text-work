from playwright.sync_api import sync_playwright
import requests
import json


OLLAMA_API = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b"

def get_hot_notes():

    notes = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.xiaohongshu.com/explore")

        input("请手动登录小红书后按回车继续...")

        page.wait_for_timeout(5000)

        elements = page.query_selector_all("section")

        for e in elements[:20]:
            try:
                text = e.inner_text().split("\n")[0]
                if len(text) > 5:
                    notes.append(text)
            except:
                pass

        browser.close()

    return notes


def analyze_with_ai(notes):

    prompt = f"""
以下是小红书当前热门笔记标题：

{notes}

请分析：

1. 这些内容的共同爆点
2. 为什么容易火
3. 爆款标题结构
4. 给我10个类似的爆款选题
"""

    r = requests.post(
        OLLAMA_API,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return r.json()["response"]


def main():

    print("正在抓取小红书热门笔记...")

    notes = get_hot_notes()

    print("\n抓取到的标题：\n")

    for n in notes:
        print("-", n)

    print("\n正在分析爆款规律...\n")

    result = analyze_with_ai(notes)

    print(result)


if __name__ == "__main__":
    main()
