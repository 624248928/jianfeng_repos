import ollama

# 获取ollama的客户端对象
client = ollama.Client(host="http://localhost:11434")

print(client.list())

print(client.show("deepseek-r1:7b"))

while True:
    prompt = input("请输入问题：")
    response = client.chat(model="deepseek-r1:7b",
                messages=[{"role": "user", "content": prompt}])
    print(response["message"]["content"])