# 数据说明

所有数据均为合成资料。每张表的首行为字段名。

价内达到阈值含端点默认行权。有效 waiver 覆盖其张数，exercise 明确指示至少该张数，不能与默认数量重复加算。资金与风险约束必须覆盖全组合的已知行权以及当前可能被指派的合理上界，未确认指派不得作为可获得冲抵的信用。优先级仅用于同等可承诺的主动和默认份额，先最大化可承诺张数，再按优先数字、系列代码稳定排序；未有指示的默认份额优先级 99。卖方指派按同席位同系列 rank 由高优先级至低顺位（小值优先）耗用短头寸。多看涨和空看跌成为期货多头，多看跌和空看涨成为空头。新旧期货分别用行权价或昨结价算当日盯市，以净头寸乘结算价、乘数和保证金率算所需期货保证金。跨标的资金共享，头寸不互相冲抵。历史原始回报身份以版本号承继。risk_marks 是下一交易日分时公布的风控参数，只用于从公布时点开始的保证金估算，不是日终盯市价。覆盖某一标的的参数只影响该标的，其余标的沿用各自最近可见的参数。

## contract_series

- `series` 期权标识
- `underlier` 标的期货标识
- `kind` call 或 put
- `strike` 行权价
- `multiple` 每张合约计价乘数
- `expires` 到期日
- `automatic_tick` 默认行权的最小实值价差

## customer_inventory

- `account` 客户
- `seat` 席位
- `contract` 期权或期货
- `units` 数量，有符号
- `rank` 卖方同档分配次序
- `blocked` 期权多头冻结量；期货为空

## cash_margin

- `account` 客户
- `cash` 开盘权益
- `other_hold` 其他交易冻结
- `premium_margin` 旧期权保证金，已算入权益但尚未释放
- `risk_limit` 最大允许新增风险敞口张数

## options_deadline

- `seat` 席位
- `cutoff` 含端点收件时间
- `contract` 期货
- `prior_settle` 昨日结算
- `exercise_fix` 行权判断结算价
- `final_settle` 当日盯市价
- `future_margin_rate` 保证金率
- `exercise_fee` 每张费用

## exercise_intents

- `request` 指示号
- `at` 收件 UTC
- `account` 客户
- `series` 合约
- `action` waive 或 exercise
- `quantity` 覆盖张数
- `priority` 数值越小资金优先级越高

## clearing_notices

- `version` 报文标识
- `known` UTC 可见时间
- `seat` 席位
- `series` 期权
- `kind` seat_short 为总指派，take 为客户行权确认
- `account` take 时使用
- `lots` 该版本的数量
- `replaces` 替代报文

## risk_marks

- `mark` 报文号
- `contract` 标的期货
- `known` UTC 公布时点
- `reference_price` 风险参考价
- `margin_rate` 适用保证金率
