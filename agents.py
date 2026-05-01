from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, List

from schema import SpatialIssue, Severity, VisionAnalysis


class BaseAgent(ABC):
    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def process(self, data: Any) -> Any:
        raise NotImplementedError


class VisionPerceptionAgent(BaseAgent):
    """
    Convert raw scene input into structured semantic observations.
    """

    def process(self, image_path: str) -> VisionAnalysis:
        print(f"[{self.name}] 正在扫描空间环境图像: {image_path}...")

        mock_vlm_output = {
            "detected_anomalies": [
                {"description": "服务器柜 03 号指示灯呈红色闪烁", "location": "机房 A 区"},
                {"description": "地板上有液体渗漏痕迹", "location": "冷却机组旁"},
            ]
        }
        return VisionAnalysis.model_validate(mock_vlm_output)


class SpatialLogicAgent(BaseAgent):
    """
    Turn observations into prioritized tasks.
    """

    def process(self, anomalies: VisionAnalysis) -> List[SpatialIssue]:
        print(f"[{self.name}] 正在进行逻辑推理与风险评估...")

        issues: List[SpatialIssue] = []
        for index, item in enumerate(anomalies.detected_anomalies):
            severity = Severity.HIGH if "液体" in item.description else Severity.MEDIUM
            action = (
                "立即派遣运维人员检查漏液点并隔离设备"
                if severity is Severity.HIGH
                else "记录日志并触发远程重启测试"
            )
            issues.append(
                SpatialIssue(
                    issue_id=f"TASK-{index:03d}",
                    description=item.description,
                    severity=severity,
                    location=item.location,
                    suggested_action=action,
                )
            )
        return issues


class DispatchAgent(BaseAgent):
    """
    Close the loop by dispatching actionable tasks downstream.
    """

    def process(self, task_list: List[SpatialIssue]) -> bool:
        print(f"[{self.name}] 正在下发执行指令...")
        for task in task_list:
            print(
                f">>> [通知推送] 发现 {task.severity.value} 级别异常！"
                f" 位置：{task.location}。"
                f" 内容：{task.description}。"
                f" 建议：{task.suggested_action}"
            )
        return True


class SpatialAgentSystem:
    def __init__(self) -> None:
        self.vision = VisionPerceptionAgent("感知中心-VLM")
        self.logic = SpatialLogicAgent("逻辑大脑-Reasoning")
        self.dispatcher = DispatchAgent("执行枢纽-Action")

    def run_cycle(self, image_source: str) -> None:
        raw_analysis = self.vision.process(image_source)
        structured_tasks = self.logic.process(raw_analysis)
        self.dispatcher.process(structured_tasks)
        print("\n[系统状态] 本轮空间治理巡检已完成。")
