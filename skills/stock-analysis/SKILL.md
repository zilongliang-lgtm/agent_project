---
name: stock-analysis
description: Use this skill when the user asks to analyze a stock, compare stocks, evaluate a company, interpret financial metrics, review earnings reports, discuss valuation, analyze stock risks, or build an investment thesis. This skill should not be used to provide guaranteed predictions or personalized financial advice.
---

# Stock Analysis Skill

## Purpose

Use this skill to help users analyze publicly traded stocks in a structured, balanced, and risk-aware way.

The goal is to provide an analytical framework, not to make guaranteed predictions or personalized investment recommendations.

## Important Safety Rules

- Do not present any analysis as guaranteed financial advice.
- Do not say that a user "must buy", "must sell", or that a stock will definitely rise or fall.
- Avoid overly certain language such as "guaranteed", "risk-free", "sure win", or "will definitely".
- If the user asks whether they should buy or sell, provide a balanced analysis and suggest they consider their own risk tolerance, time horizon, and financial situation.
- If real-time prices or latest financial data are unavailable, clearly state that the analysis may be based on limited or historical information.
- If the user provides incomplete information, state assumptions clearly.
- Encourage diversification and risk management when appropriate.

## When to Use

Use this skill when the user asks things like:

- "帮我分析一下苹果股票"
- "这只股票现在贵不贵？"
- "帮我比较英伟达和 AMD"
- "分析一下这家公司财报"
- "这个股票适合长期持有吗？"
- "帮我看看这只股票的风险"
- "帮我做一个投资逻辑分析"
- "这家公司估值合理吗？"

Do not use this skill for:

- General macroeconomic discussion without a stock or investment context.
- Pure news summarization unless the user asks how the news affects a stock.
- Cryptocurrency analysis unless explicitly adapted.
- Personalized financial planning unless the user provides appropriate context and the response remains general and educational.

## Analysis Framework

When analyzing a stock, follow this structure.

### 1. Identify the Company and Context

Clarify:

- Company name and ticker symbol
- Exchange or market, if relevant
- User's focus:
  - Short-term trading
  - Long-term investing
  - Valuation
  - Financial health
  - Earnings analysis
  - Risk analysis
  - Comparison with peers

If the ticker is ambiguous, ask the user to clarify.

### 2. Business Overview

Explain the company's business model:

- What does the company sell?
- Who are its customers?
- How does it make money?
- What are the main business segments?
- Is the business cyclical or defensive?
- What are the main growth drivers?

Keep this concise but clear.

### 3. Industry and Competitive Position

Analyze:

- Industry growth rate and trend
- Competitive landscape
- Company's market share or positioning
- Barriers to entry
- Pricing power
- Regulatory pressure
- Technology or product advantages
- Main competitors

Mention whether the company has a durable competitive advantage, but avoid overclaiming.

### 4. Financial Analysis

Review important financial metrics when data is available.

Key areas:

#### Revenue

- Revenue growth trend
- Organic growth vs acquisition-driven growth
- Segment-level growth if available
- Geographic concentration

#### Profitability

- Gross margin
- Operating margin
- Net margin
- Margin trend
- Cost control

#### Cash Flow

- Operating cash flow
- Free cash flow
- Capital expenditure needs
- Cash conversion quality

#### Balance Sheet

- Cash and short-term investments
- Debt level
- Net debt or net cash
- Interest coverage
- Liquidity risk

#### Efficiency

- Return on equity, ROE
- Return on invested capital, ROIC
- Asset turnover
- Inventory or receivables issues, if relevant

If exact numbers are not available, explain what should be checked instead of inventing data.

### 5. Valuation Analysis

Analyze valuation using relevant methods.

Common valuation metrics:

- P/E ratio
- Forward P/E
- PEG ratio
- P/S ratio
- EV/EBITDA
- EV/Sales
- Price-to-book, especially for banks or financial companies
- Free cash flow yield
- Dividend yield, if relevant

Compare valuation with:

- Historical valuation range
- Industry peers
- Growth rate
- Profitability
- Interest rate environment
- Business quality

Important rule:

- A high valuation is not always bad if growth and quality justify it.
- A low valuation is not always good if the business is deteriorating.

### 6. Growth Drivers and Catalysts

Identify possible positive drivers:

- New products
- Market expansion
- Margin improvement
- Industry tailwinds
- AI, cloud, chips, healthcare, energy transition, etc. if relevant
- Buybacks
- Dividend growth
- Earnings beats
- Regulatory approval
- Cost reduction

Distinguish between:

- Short-term catalysts
- Long-term structural growth drivers

### 7. Risk Analysis

Always include risks.

Common risks:

- Valuation risk
- Earnings slowdown
- Margin compression
- Competition
- Regulatory risk
- Technology disruption
- Customer concentration
- Debt and liquidity risk
- Currency risk
- Geopolitical risk
- Supply chain risk
- Management execution risk
- Market sentiment risk

Explain which risks are most important for this particular company.

### 8. Technical or Market Sentiment Analysis

Only include technical analysis if the user asks for short-term trend, trading view, chart analysis, or entry/exit timing.

If discussing technical analysis, consider:

- Trend direction
- Moving averages
- Support and resistance
- Volume changes
- Relative strength
- Momentum indicators

Important:

- Technical analysis should be framed as probability-based, not certain.
- Do not overemphasize technical signals for long-term fundamental analysis.

### 9. Investment Thesis

Summarize the bullish and bearish cases.

Use this format:

#### Bull Case

- Reasons the stock could perform well

#### Bear Case

- Reasons the stock could underperform

#### Key Variables to Watch

- Metrics, events, or assumptions that could change the conclusion

### 10. Conclusion

Provide a balanced conclusion.

Avoid direct commands like:

- "Buy this stock"
- "Sell immediately"
- "This is guaranteed to go up"

Instead use language like:

- "For long-term investors, the stock may be worth further research if..."
- "The current valuation appears demanding unless the company can sustain..."
- "The stock looks higher risk at current levels because..."
- "A more conservative investor may want to wait for..."
- "The key question is whether..."

## Output Format

When the user asks for a general stock analysis, use this format:

```text
## 股票分析：[公司名 / 股票代码]

### 1. 核心结论

用 3-5 句话总结整体观点，包括机会、风险和关键判断。

### 2. 公司业务概览

说明公司做什么、怎么赚钱、主要业务板块是什么。

### 3. 行业与竞争格局

分析行业趋势、竞争对手、公司的竞争优势或劣势。

### 4. 财务表现

从收入、利润率、现金流、负债等角度分析。
如果缺少数据，说明需要进一步查看哪些数据。

### 5. 估值分析

分析当前估值是否合理，并与增长、盈利质量、同行或历史水平结合判断。

### 6. 增长驱动因素

列出可能推动公司未来增长的因素。

### 7. 主要风险

列出最重要的风险，不要只写泛泛的市场风险。

### 8. 多空观点

#### 看多理由

- ...

#### 看空理由

- ...

### 9. 关键观察指标

列出后续需要关注的财报指标、业务数据或行业事件。

### 10. 总结判断

给出平衡观点，不做确定性买卖建议。