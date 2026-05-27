import streamlit as st
import ollama
import time
from openai import OpenAI
import os

# 获取client客户端
client = OpenAI(api_key=os.getenv("API_KEY", "sk-8cd637618b7d47f9a4b834630c7535bd"), base_url=os.getenv("BASE_URL","https://api.deepseek.com/v1") )

# 从会话状态中获取对话信息，如果没有则声明一个空的数组
if 'message' not in st.session_state:
    st.session_state['message'] = []

# 声明标题
st.title("翠花聊天助手")

# 标题和对话容器的分隔符
st.divider()

# 录入框，手机用户输入的问题
prompt = st.chat_input("请输入客官的问题：")

if prompt:
    # 将本次问题添加到历史对话中
    st.session_state['message'].append({"role": "user", "content": prompt})

    # 用户问题展示
    for message in st.session_state['message']:
        st.chat_message(message['role']).markdown(message['content'])


    with st.spinner("翠花正在思考中..."):
        # time.sleep(2)
        # 调用deepseek大模型接口
        response = client.chat.completions.create(
            model="deepseek-v4-flash",
            messages=[{"role": "user", "content": prompt}],
            stream=False
        )
        print(response)
        # 把翠花回复添加到历史对话中
        st.session_state['message'].append({"role": "assistant", "content": response.choices[0].message.content})
        # 在页面上展示翠花回复的内容
        st.chat_message("assistant").markdown(response.choices[0].message.content)






