import whisper

# 加载最小模型
model = whisper.load_model("tiny")

# 识别音频
result = model.transcribe("audio.mp3", language="zh")

# 输出结果
print("识别结果：")
print(result["text"])

# 保存结果
with open("result.txt", "w", encoding="utf-8") as f:
    f.write(result["text"])