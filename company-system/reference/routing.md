# Routing reference — departments, naming, escalation

Read this when: setting up, renaming departments, writing the org chart, or unsure which department owns a topic.

## Department naming

Every department side chat is named **「职能-部门」** (function-department), e.g. `环境管理-技术部`. The five default departments:

| 部门 | 职能侧聊命名 | 管什么 |
|---|---|---|
| 技术部 | 环境管理-技术部 | 安装部署、基础设施、技能与连接器（先审后装）、自建面板/小站 |
| 内容部 | 视频管理-内容部 | 视频、播客、图文内容、形象/头像 |
| 行政部 | 账号管理-行政部 | 注册登录、账号、域名、密钥与密码（只记"存在"，不记值） |
| 财务部 | 财务管理-财务部 | 赚钱副业、预算、免费资源筛选 |
| 运营部 | 自动化运营-运营部 | 自动化、网关/机器人、定时任务、省 token 体系 |

Rename the functions to fit the user; keep the `职能-部门` shape so routing stays readable at a glance. Write the org chart (template: `../templates/org-chart.md`) into the user's rules or cheat sheet, so every chat routes the same way.

## Routing rules in full

1. **Triage first （分级派活）.** Answer directly at the dispatch desk when ALL three hold: needs no department context, at most one quick check, answerable within ~2 minutes. No routing, no evidence file, no process. Everything else (installs/deploys, research, registrations, batch processing) gets routed: classify → send the task to the matching department chat as a self-contained brief (goal, constraints, what "done" looks like). Routing overhead must never cost more than the task itself.
2. **No matching department? Create it first** (with the naming rule), then route. Never do real work at the dispatch desk just because the department doesn't exist yet, and don't ask the Boss whether to create it.
3. **Escalation ladder:** employee → department lead (the agent itself, hands-on) → Boss, and the last step only for money / privacy / irreversible. Employees are invoked per task; no standing sub-teams, no permanently running agents unless the user approved them.
4. When done, the department's conclusion (result + key facts, not the process) is reported back to the dispatch desk. The main chat, if the user uses it, gets only what is truly important; if they don't, conclusions live at the dispatch desk only.
5. Follow-ups on the same topic go back to the same department chat, even if the Boss mentions them elsewhere.
