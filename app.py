import streamlit as st
from google import genai

# 创建客户端
client = genai.Client(
    api_key="AIzaSyDK1SYQ8AWC_wsn33fKMPPxeitBkyTt440"
)

# 网页标题
st.title("我的第一个AI文案生成器")

# 输入框
user_input = st.text_input("请输入商品信息")

# 按钮
if st.button("生成文案"):

    if user_input:

        with st.spinner("AI正在思考中..."):

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"""
                请帮我生成：

                1. 商品标题
                2. 小红书文案
                3. 广告语

                商品信息：
                {user_input}
                """
            )

            st.success("生成完成！")

            st.write(response.text)

    else:
        st.warning("请输入内容")