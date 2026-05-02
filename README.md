
# Multi-Agent 协同运营自动化系统

一个适合展示给 AI / Agent 项目申请的完整 Demo。

## 功能
- Planner Agent：任务拆解
- Research Agent：信息收集
- Content Agent：生成内容
- Review Agent：审核输出
- Manager Agent：统一调度

## 技术栈
- Python
- FastAPI
- OpenAI Compatible API
- Async Workflow

## 安装

```bash
pip install -r requirements.txt
```

## 配置

修改 `.env`

```env
OPENAI_API_KEY=your_key
OPENAI_BASE_URL=https://api.openai.com/v1
MODEL=gpt-4o-mini
```

## 启动

```bash
uvicorn app:app --reload
```

## API

POST /run

```json
{
  "task": "为小米 AI 产品生成一套抖音运营方案"
}
```
