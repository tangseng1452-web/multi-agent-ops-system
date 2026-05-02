
from agents import (
    PlannerAgent,
    ResearchAgent,
    ContentAgent,
    ReviewAgent
)


class MultiAgentWorkflow:

    def __init__(self):
        self.planner = PlannerAgent()
        self.researcher = ResearchAgent()
        self.creator = ContentAgent()
        self.reviewer = ReviewAgent()

    def run(self, task):

        plan = self.planner.run(
            f'''
            将以下任务拆解为详细执行步骤：

            {task}

            输出：
            1. 目标
            2. 用户画像
            3. 内容方向
            4. 发布策略
            '''
        )

        research = self.researcher.run(
            f'''
            基于以下运营规划做市场研究：

            {plan}

            输出：
            - 热门趋势
            - 用户偏好
            - 推荐策略
            '''
        )

        content = self.creator.run(
            f'''
            根据以下内容生成完整运营方案：

            规划：
            {plan}

            调研：
            {research}

            输出：
            - 7天内容日历
            - 爆款标题
            - 视频脚本
            - CTA
            '''
        )

        review = self.reviewer.run(
            f'''
            请审核以下运营方案并优化：

            {content}

            输出：
            - 问题
            - 优化建议
            - 最终版本
            '''
        )

        return {
            "plan": plan,
            "research": research,
            "content": content,
            "review": review
        }
