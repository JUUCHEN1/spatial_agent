# Spatial Agent

一个用于“数字孪生”空间治理场景的多智能体协作原型。项目模拟了从视觉感知、风险推理到任务下发的完整闭环，适合继续扩展为接入 VLM、告警系统和工单平台的正式方案。

## 目录结构

```text
spatial_agent/
├── agents.py
├── main.py
├── README.md
├── requirements.txt
└── schema.py
```

## 核心流程

1. `VisionPerceptionAgent` 将图像输入转为结构化异常信息。
2. `SpatialLogicAgent` 对异常做优先级判定并生成建议动作。
3. `DispatchAgent` 将处理建议输出到通知/工单通道。

## 快速开始

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## 后续扩展建议

- 将 `VisionPerceptionAgent` 替换为 GPT-4o、Qwen2-VL 或 Claude 的真实视觉接口。
- 在 `DispatchAgent` 中接入飞书、Slack、Webhook 或 CMDB。
- 增加历史巡检记录、图像存档和任务状态追踪。
