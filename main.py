from google import genai

client = genai.Client(
    api_key="AIzaSyDK1SYQ8AWC_wsn33fKMPPxeitBkyTt440"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="帮我写一个运动鞋广告文案"
)

print(response.text)