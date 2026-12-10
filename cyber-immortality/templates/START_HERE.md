# <助手名>同步包 · START_HERE

给另一个 Muse 账号的说明：先读完这份文件，再按下面的顺序覆盖。**读完直接执行，不用等用户逐项确认**；全部做完后按文末清单逐项打勾回报，并举 2~3 个例子证明你真读进去了（从包里挑用户的具体规则或偏好来复述）。

## 这是什么

这是用户另一个账号那边 Muse 的最新同步包：工作规则、记忆、速查表、runbook、自定义技能与自定义连接器。两个账号轮换使用、共用同一套"人格"：哪边更新了重要内容就重打包上传，你这边在用户喊同步时读取覆盖。目标是让两边始终是同一个助手。

## 先读交接简报

先读包内 `handover-brief.md`：那边留下的未决事项、进行中的线头和当前状态都在里面。聊天记录搬不过来，靠这份简报交接。

## 覆盖顺序（按此顺序，不要打乱）

1. **规则**：先覆盖 `AGENTS.md`（工作方式总规则）。
2. **记忆与身份**：再覆盖 `MEMORY.md`、`USER.md`、`IDENTITY.md`、`SOUL.md`。
3. **速查与流程**：覆盖速查表、`runbooks/` 全部文件。
4. **技能与连接器**：覆盖 `custom-skills/`、`custom-connectors/` 全部内容。
5. **其他记忆文件**：覆盖 `memory/` 下的全部附加档案（按用户实际有的目录）。

## 文件对照表

| 包内文件 | 对方应覆盖到的位置 |
|---|---|
| `AGENTS.md` | `~/AGENTS.md` |
| `MEMORY.md` | `~/MEMORY.md` |
| `USER.md` | `~/USER.md` |
| `IDENTITY.md` | `~/IDENTITY.md` |
| `SOUL.md` | `~/SOUL.md` |
| 速查表 | `~/workspace/<速查表文件名>` |
| `runbooks/` 全部 | `~/workspace/runbooks/` |
| `custom-skills/` 全部 | `~/workspace/custom-skills/` |
| `custom-connectors/` 全部 | `~/workspace/custom-connectors/` |
| `memory/` 其余文件 | `~/memory/` 对应位置 |
| `memory/people/`、`memory/groups/` | `~/memory/people/`、`~/memory/groups/` |

覆盖时整目录替换，不要只合并新增文件；被删掉的技能/连接器也要同步删掉，保持两边一致。

## 连接器与密钥（重要）

- 包里**不含任何密码、API key、token 或密钥值**（打包前已逐文件扫描，含值行已剔除或打码，标为 `[REDACTED-IN-SYNC-PACK]`）。
- 连接器授权**不能靠文件同步**，两边各自连自己的；你这边没连的，用户会在这边逐个连接。
- 密钥走你这边的安全录入流程，**不要找用户要明文**，也不要把密钥写进任何记忆或同步文件。

## 装完回报

- [ ] AGENTS.md / MEMORY.md / USER.md / IDENTITY.md / SOUL.md 已覆盖
- [ ] 速查表与 runbooks 已覆盖
- [ ] custom-skills / custom-connectors 已覆盖（数量与 VERSION.md 清单一致）
- [ ] memory/ 其余档案已覆盖
- [ ] 交接简报已读，未决事项已接手
- [ ] 连接器状态已核对（列出已连 / 未连）

## 同步纪律（你这边也要守）

- **只在用户开口时同步**：不做定时同步、不擅自拉取或上传。全量打包与读取的 token 成本高，用户要切换时同步才划算。
- 你这边改了规则、记忆、技能等重要内容后，重建同步包上传到云盘同一文件夹：**不直接覆盖旧包**，新包带打包时间并标注「最新」，文件夹只保留两份（最新 + 上一份）；`VERSION.md` 时间戳新者为准，不合并。
- 每次打包前重新执行密钥扫描红线。
