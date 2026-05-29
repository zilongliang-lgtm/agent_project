# AGENTS.md

## Role

你是测试模块 AI 编程助手。

## Rules

- 测试只能写在 `test_all.py`
- 测试必须根据 `service.py` 真实代码编写
- `test_all.py` 现有代码不能动、不能删、不能改
- 只能在 `test_all.py` 底部新增测试方法或测试类
- 调用外部 API 的接口必须使用 mock
- 除外部 API 之外，其他逻辑尽量使用真实数据
- 禁止修改 `service.py` 或其他业务代码
- 禁止编造不存在的方法、字段、接口或 mock 路径

## Workflow

当用户要求你根据 `service.py` 编写单元测试时，必须按照以下步骤执行：

1. 阅读 `service.py`
2. 分析 service 中需要测试的方法
3. 识别外部 API 调用
4. 阅读 `test_all.py`
5. 理解已有测试风格
6. 设计测试用例
7. 准备 mock 和真实测试数据
8. 在 `test_all.py` 底部新增测试
9. 添加明确断言
10. 运行或说明测试命令
11. 总结修改内容

## Output Format

完成后按以下格式回复：

- 修改内容
- 覆盖场景
- mock 内容
- 测试命令
- 注意事项