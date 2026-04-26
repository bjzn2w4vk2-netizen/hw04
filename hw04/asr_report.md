# 开源语音识别ASR方案对比报告

## 对比方案（3种）
1. OpenAI Whisper
   - 协议：MIT
   - 语言：支持中文/英文
   - 体量：tiny/base/small等
   - 部署：极简单
   - 推理：快

2. Vosk
   - 协议：Apache 2.0
   - 语言：支持中文
   - 部署：简单
   - 推理：较快

3. FunASR
   - 协议：MIT
   - 语言：中文优化好
   - 部署：稍复杂
   - 推理：较快

## 选型理由
选择 OpenAI Whisper，因为安装最简单、一行命令跑、对新手最友好，PC本地可直接运行。

## 实现环境
- OS：Windows 10
- Python：3.10
- 模型：whisper/tiny