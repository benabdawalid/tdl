# Trading Recommender Agent - Technical Documentation

## Executive Summary

The Trading Recommender Agent is an intelligent system designed to monitor geopolitical events and economic news, analyze their potential impact on gold, silver, and EUR/USD markets, and provide actionable trading recommendations. The system leverages natural language processing, historical pattern recognition, and machine learning to deliver timely, high-confidence trading signals.

## System Architecture Overview

### Core Components

1. **Data Ingestion Layer** - Real-time news and market data collection
2. **NLP Processing Engine** - News classification and sentiment analysis  
3. **Impact Assessment Module** - Quantifies potential market movements
4. **Recommendation Engine** - Generates actionable trading signals
5. **Learning System** - Continuous improvement through feedback loops
6. **Alert Dispatcher** - Multi-channel notification system
7. **Wallet Simulator** - Paper trading and performance tracking

## Recommendation Format Specification

### Standard Recommendation Structure

All recommendations follow a standardized JSON format for consistency and automated processing:

```json
{
  "recommendation_id": "REC_20250929_001",
  "timestamp": "2025-09-29T14:30:00Z",
  "alert_level": "HIGH",
  "ttl_minutes": 240,
  
  "market_impact": {
    "assets_affected": ["XAUUSD", "XAGUSD", "EURUSD"],
    "primary_direction": "RISK_OFF",
    "volatility_expectation": "ELEVATED",
    "timeframe": "SHORT_TERM"
  },
  
  "trading_signals": [
    {
      "asset": "XAUUSD",
      "action": "BUY",
      "confidence": 0.75,
      "entry_zone": [2650.30, 2655.00],
      "stop_loss": 2635.00,
      "take_profit": [2665.00, 2680.00, 2695.00],
      "position_size": {
        "conservative": "1-2%",
        "moderate": "2-3%",
        "aggressive": "3-5%"
      },
      "expected_move": "+0.8% to +1.5%",
      "risk_reward_ratio": "1:2.5"
    }
  ],
  
  "trigger_event": {
    "event_type": "GEOPOLITICAL_ESCALATION",
    "headline": "NATO announces emergency session following border incident",
    "sources": [
      {"name": "Reuters", "url": "...", "credibility": 0.95},
      {"name": "Bloomberg", "url": "...", "credibility": 0.93}
    ],
    "location": "Eastern Europe",
    "impact_score": 8.5,
    "related_events": ["EVENT_20250928_003", "EVENT_20250927_001"]
  },
  
  "analysis": {
    "rationale": "Historical analysis shows gold rallies 1.5-2% within 48 hours in 73% of similar geopolitical escalations. Current technical setup supports upside with strong support at 2635.",
    "risk_factors": [
      "Potential diplomatic resolution",
      "Central bank intervention",
      "Options expiry at 2660 level"
    ],
    "correlation_notes": "EUR likely to weaken due to proximity to conflict zone. Silver expected to outperform gold with 1.5x beta.",
    "contrarian_view": "Markets may have already priced in escalation risk given recent rally"
  },
  
  "historical_context": {
    "similar_events": 45,
    "success_rate": 0.73,
    "avg_peak_move": "+2.3%",
    "avg_time_to_peak": "36 hours",
    "false_signal_rate": 0.18
  },
  
  "metadata": {
    "model_version": "2.1.0",
    "confidence_factors": {
      "news_clarity": 0.90,
      "source_agreement": 0.85,
      "technical_alignment": 0.70,
      "sentiment_strength": 0.80
    }
  }
}
```

### Alert Level Definitions

| Level | Color | Urgency | Response Time | Typical Trigger |
|-------|-------|---------|---------------|-----------------|
| **CRITICAL** | Red | Immediate | < 5 minutes | Major geopolitical event, central bank surprise |
| **HIGH** | Orange | Urgent | < 1 hour | Significant economic data miss, escalating tensions |
| **MEDIUM** | Yellow | Important | < 4 hours | Policy speculation, moderate risk events |
| **LOW** | Blue | Monitor | < 24 hours | Developing situations, technical setups |
| **INFO** | Gray | Awareness | As convenient | Market commentary, position updates |

### Notification Channels

- **Push Notifications**: Critical and High alerts
- **Email Digest**: All levels with daily summary
- **SMS**: Critical only (configurable)
- **Webhook**: All levels for automated trading systems
- **Dashboard**: Real-time feed with filtering options

## News Classification Framework

### Source Reliability Tiers

#### Tier 1 - Primary Sources (Credibility: 0.90-1.00)
- **Central Banks**: Federal Reserve, ECB, BoE, BoJ, SNB, PBoC
- **Government Official**: White House, EU Commission, Finance Ministries
- **Premium Wire Services**: Reuters, Bloomberg Terminal, DJ Newswires
- **Statistical Agencies**: BLS, Eurostat, ONS

#### Tier 2 - Market Intelligence (Credibility: 0.75-0.89)
- **Financial Press**: Financial Times, Wall Street Journal, The Economist
- **Market Platforms**: MarketWatch, Investing.com, Trading Economics
- **Broadcast Financial**: CNBC, Bloomberg TV, Fox Business
- **Regional Leaders**: Nikkei, Handelsblatt, Les Echos

#### Tier 3 - Specialized Analysis (Credibility: 0.60-0.74)
- **Metal Focus**: Kitco, BullionVault, Gold.org (WGC)
- **FX Specialists**: DailyFX, ForexLive, FXStreet
- **Geopolitical Intel**: Stratfor, Geopolitical Futures, CSIS
- **Alternative Data**: Twitter verified accounts, Google Trends

### Impact Categories & Scoring

```python
IMPACT_MATRIX = {
    "MILITARY_CONFLICT": {
        "base_weight": 0.90,
        "keywords": [
            "invasion", "missile", "strike", "military", "war", 
            "troops", "combat", "casualties", "nuclear"
        ],
        "entities": ["NATO", "Pentagon", "Kremlin", "IDF"],
        "asset_correlations": {
            "GOLD": +0.85,
            "SILVER": +0.75,
            "EUR_USD": -0.70,
            "CRUDE_OIL": +0.80
        },
        "volatility_multiplier": 2.5,
        "decay_rate": 0.15  # Impact decays 15% per day
    },
    
    "CENTRAL_BANK_POLICY": {
        "base_weight": 0.85,
        "keywords": [
            "rate", "hike", "cut", "QE", "taper", "policy", 
            "inflation", "dot plot", "forward guidance"
        ],
        "entities": ["Fed", "ECB", "Powell", "Lagarde", "FOMC"],
        "asset_correlations": {
            "GOLD": -0.60,
            "SILVER": -0.55,
            "EUR_USD": +0.80,
            "BOND_YIELDS": +0.90
        },
        "volatility_multiplier": 2.0,
        "decay_rate": 0.25
    },
    
    "SANCTIONS_TRADE": {
        "base_weight": 0.75,
        "keywords": [
            "sanctions", "tariff", "embargo", "trade war", 
            "restrictions", "blacklist", "export ban"
        ],
        "entities": ["OFAC", "Commerce Dept", "WTO", "SWIFT"],
        "asset_correlations": {
            "GOLD": +0.65,
            "SILVER": +0.60,
            "EUR_USD": -0.45,
            "EMERGING_FX": -0.70
        },
        "volatility_multiplier": 1.8,
        "decay_rate": 0.10
    },
    
    "POLITICAL_INSTABILITY": {
        "base_weight": 0.70,
        "keywords": [
            "coup", "election", "protest", "resignation", 
            "impeachment", "collapse", "crisis", "unrest"
        ],
        "entities": ["Parliament", "Congress", "President", "PM"],
        "asset_correlations": {
            "GOLD": +0.55,
            "SILVER": +0.50,
            "EUR_USD": -0.40,
            "LOCAL_CURRENCY": -0.80
        },
        "volatility_multiplier": 1.6,
        "decay_rate": 0.20
    },
    
    "ECONOMIC_DATA": {
        "base_weight": 0.60,
        "keywords": [
            "GDP", "jobs", "NFP", "CPI", "retail", "PMI", 
            "unemployment", "earnings", "housing"
        ],
        "entities": ["BLS", "Census", "Conference Board", "ISM"],
        "asset_correlations": {
            "GOLD": -0.35,
            "SILVER": -0.30,
            "EUR_USD": +0.50,
            "EQUITY_INDEX": +0.70
        },
        "volatility_multiplier": 1.3,
        "decay_rate": 0.50
    },
    
    "NATURAL_DISASTER": {
        "base_weight": 0.55,
        "keywords": [
            "earthquake", "hurricane", "tsunami", "flood", 
            "wildfire", "pandemic", "catastrophe"
        ],
        "entities": ["FEMA", "WHO", "Red Cross", "USGS"],
        "asset_correlations": {
            "GOLD": +0.40,
            "SILVER": +0.35,
            "EUR_USD": 0.00,
            "INSURANCE": -0.60
        },
        "volatility_multiplier": 1.4,
        "decay_rate": 0.30
    }
}
```

### Impact Scoring Algorithm

The system calculates a composite impact score using multiple factors:

```python
def calculate_impact_score(event):
    # Base category score
    category_score = IMPACT_MATRIX[event.category]["base_weight"]
    
    # Source credibility adjustment
    source_score = max([source.credibility for source in event.sources])
    
    # Sentiment magnitude (0-1 scale)
    sentiment_score = abs(event.sentiment_score)
    
    # Geographic relevance (distance from major markets)
    geo_score = calculate_geographic_relevance(event.location)
    
    # Time decay factor
    hours_elapsed = (datetime.now() - event.timestamp).total_seconds() / 3600
    decay_rate = IMPACT_MATRIX[event.category]["decay_rate"]
    time_factor = math.exp(-decay_rate * hours_elapsed / 24)
    
    # Market pre-positioning (contrarian factor)
    positioning_factor = analyze_market_positioning(event.affected_assets)
    
    # Composite calculation
    raw_score = (
        category_score * 0.35 +
        source_score * 0.25 +
        sentiment_score * 0.20 +
        geo_score * 0.10 +
        positioning_factor * 0.10
    )
    
    # Apply time decay and volatility multiplier
    final_score = raw_score * time_factor * event.volatility_multiplier
    
    return min(10.0, final_score)  # Cap at 10
```

## Data Processing Pipeline

### Stage 1: Data Ingestion

```yaml
news_sources:
  rss_feeds:
    - url: "https://feeds.bloomberg.com/markets/news.rss"
      interval: 60  # seconds
      priority: HIGH
    - url: "https://www.reuters.com/rssFeed/worldNews"
      interval: 120
      priority: HIGH
      
  apis:
    - service: "Reuters News API"
      endpoint: "/v1/news/headlines"
      auth: "bearer_token"
      rate_limit: 500/hour
    - service: "Bloomberg Terminal API"
      endpoint: "/news/top"
      auth: "session_key"
      
  websockets:
    - service: "ForexLive"
      url: "wss://api.forexlive.com/stream"
      channels: ["breaking", "central_banks"]
      
  social_media:
    - platform: "Twitter"
      accounts: ["@federalreserve", "@ecb", "@bankofengland"]
      filter: "verified_only"
```

### Stage 2: NLP Processing

```python
class NewsProcessor:
    def process_article(self, article):
        # 1. Language detection and translation
        language = detect_language(article.text)
        if language != 'en':
            article.text = translate_to_english(article.text)
        
        # 2. Entity extraction
        entities = self.extract_entities(article.text)
        # - People (central bankers, politicians)
        # - Organizations (central banks, governments)
        # - Locations (countries, cities)
        # - Monetary values
        # - Percentages and statistics
        
        # 3. Event detection
        events = self.detect_events(article.text)
        # - Action (announced, decided, attacked)
        # - Actor (who performed the action)
        # - Target (what/who was affected)
        # - Time (when it happened/will happen)
        
        # 4. Sentiment analysis
        sentiment = self.analyze_sentiment(article.text)
        # - Overall sentiment (-1 to +1)
        # - Confidence score
        # - Key sentiment phrases
        
        # 5. Category classification
        category = self.classify_category(article.text, entities, events)
        
        # 6. Urgency detection
        urgency = self.detect_urgency(article.text)
        # Keywords: "breaking", "urgent", "emergency", "immediate"
        
        return ProcessedArticle(
            entities=entities,
            events=events,
            sentiment=sentiment,
            category=category,
            urgency=urgency,
            impact_score=self.calculate_impact(all_factors)
        )
```

### Stage 3: Market Context Integration

```python
class MarketContextAnalyzer:
    def analyze_current_context(self, asset):
        context = {
            # Technical levels
            "price_vs_support": self.distance_from_support(asset),
            "price_vs_resistance": self.distance_from_resistance(asset),
            "trend_strength": self.calculate_trend_strength(asset),
            "volatility_regime": self.identify_volatility_regime(asset),
            
            # Positioning data
            "cot_positioning": self.get_cot_data(asset),
            "options_flow": self.analyze_options_flow(asset),
            "put_call_ratio": self.get_put_call_ratio(asset),
            
            # Seasonality
            "seasonal_tendency": self.check_seasonality(asset),
            "month_end_effects": self.check_month_end(asset),
            
            # Correlation status
            "correlation_stability": self.check_correlation_regime(asset),
            "intermarket_signals": self.scan_related_markets(asset)
        }
        return context
```

## Learning System

### Feedback Loop Architecture

```python
class LearningEngine:
    def __init__(self):
        self.recommendation_history = []
        self.pattern_database = PatternDB()
        self.model_weights = self.load_weights()
    
    def track_recommendation(self, rec_id, recommendation):
        """Track issued recommendation for later analysis"""
        self.recommendation_history.append({
            'id': rec_id,
            'timestamp': recommendation.timestamp,
            'prediction': recommendation.trading_signals,
            'trigger': recommendation.trigger_event,
            'confidence': recommendation.confidence
        })
    
    def evaluate_outcome(self, rec_id, market_data):
        """Evaluate recommendation performance"""
        rec = self.get_recommendation(rec_id)
        
        outcome = {
            'hit_target': self.check_targets_hit(rec, market_data),
            'max_adverse': self.calculate_max_adverse(rec, market_data),
            'time_to_target': self.calculate_time_to_target(rec, market_data),
            'realized_pnl': self.calculate_pnl(rec, market_data)
        }
        
        # Update pattern database
        self.pattern_database.add_outcome(
            pattern=rec.trigger_event,
            outcome=outcome
        )
        
        # Adjust model weights
        self.update_weights(rec, outcome)
        
        return outcome
    
    def update_weights(self, recommendation, outcome):
        """Dynamically adjust scoring weights based on performance"""
        if outcome['hit_target']:
            # Increase weight for successful pattern
            factor = 1.0 + (0.1 * outcome['realized_pnl'])
            self.increase_pattern_weight(recommendation.trigger_event, factor)
        else:
            # Decrease weight for failed pattern
            factor = 0.9
            self.decrease_pattern_weight(recommendation.trigger_event, factor)
        
        # Adjust for market regime
        self.adapt_to_regime_change()
```

### Pattern Recognition Database

```sql
CREATE TABLE event_patterns (
    pattern_id UUID PRIMARY KEY,
    event_type VARCHAR(50),
    event_signature JSON,
    occurrence_count INT,
    success_count INT,
    avg_gold_move DECIMAL(5,2),
    avg_silver_move DECIMAL(5,2),
    avg_eurusd_move DECIMAL(5,4),
    avg_time_to_peak INT,  -- hours
    confidence_score DECIMAL(3,2),
    last_occurrence TIMESTAMP,
    metadata JSON
);

CREATE TABLE pattern_outcomes (
    outcome_id UUID PRIMARY KEY,
    pattern_id UUID REFERENCES event_patterns,
    recommendation_id VARCHAR(100),
    predicted_move DECIMAL(5,2),
    actual_move DECIMAL(5,2),
    prediction_accuracy DECIMAL(3,2),
    market_conditions JSON,
    timestamp TIMESTAMP
);
```

## Scheduling System

### Execution Schedule

```yaml
schedules:
  continuous:
    - name: "news_monitor"
      interval: "*/30 seconds"
      function: "scan_news_feeds"
      
    - name: "price_monitor"
      interval: "*/5 seconds"
      function: "check_price_alerts"
      markets: ["XAUUSD", "XAGUSD", "EURUSD"]
  
  periodic:
    - name: "economic_calendar"
      cron: "0 7 * * 1-5"  # 7 AM weekdays
      function: "analyze_daily_calendar"
      
    - name: "cot_report"
      cron: "30 15 * * 5"  # Friday 3:30 PM
      function: "process_cot_data"
      
    - name: "sentiment_summary"
      cron: "0 */4 * * *"  # Every 4 hours
      function: "compile_sentiment_report"
  
  event_driven:
    - trigger: "central_bank_meeting"
      offset: "-30 minutes"
      function: "prepare_cb_analysis"
      
    - trigger: "major_data_release"
      offset: "-5 minutes"
      function: "position_check"
      
    - trigger: "market_close"
      offset: "+15 minutes"
      function: "daily_performance_review"
```

## Wallet Simulation

### Virtual Portfolio Management

```python
class WalletSimulator:
    def __init__(self, initial_balance=100000):
        self.balance = initial_balance
        self.positions = {}
        self.transaction_history = []
        self.performance_metrics = {}
        
    def execute_recommendation(self, recommendation):
        """Execute trading recommendation in simulator"""
        for signal in recommendation.trading_signals:
            position_size = self.calculate_position_size(
                signal.position_size,
                signal.stop_loss
            )
            
            position = Position(
                asset=signal.asset,
                direction=signal.action,
                size=position_size,
                entry_price=signal.entry_zone[0],
                stop_loss=signal.stop_loss,
                take_profits=signal.take_profit,
                recommendation_id=recommendation.id
            )
            
            self.positions[position.id] = position
            self.transaction_history.append(position.to_transaction())
            
    def calculate_metrics(self):
        """Calculate performance metrics"""
        return {
            'total_return': self.calculate_return(),
            'sharpe_ratio': self.calculate_sharpe(),
            'max_drawdown': self.calculate_max_drawdown(),
            'win_rate': self.calculate_win_rate(),
            'avg_win_loss_ratio': self.calculate_win_loss_ratio(),
            'profit_factor': self.calculate_profit_factor()
        }
```

## Risk Management

### Position Sizing Algorithm

```python
def calculate_position_size(account_balance, risk_per_trade, stop_loss_distance):
    """
    Kelly Criterion modified for practical trading
    """
    # Basic 2% rule
    basic_risk = account_balance * 0.02
    
    # Adjust for confidence level
    confidence_adjusted = basic_risk * confidence_score
    
    # Volatility adjustment
    current_volatility = get_current_volatility()
    historical_volatility = get_historical_volatility()
    volatility_ratio = historical_volatility / current_volatility
    
    # Final position size
    position_value = (confidence_adjusted * volatility_ratio) / stop_loss_distance
    
    # Apply maximum position limits
    max_position = account_balance * 0.10  # Max 10% per position
    
    return min(position_value, max_position)
```

## System Monitoring & Alerts

### Health Check Dashboard

```yaml
monitoring:
  system_health:
    - metric: "feed_latency"
      threshold: 1000  # ms
      alert: "WARNING"
      
    - metric: "recommendation_accuracy"
      threshold: 0.60  # 60% minimum
      window: "7 days"
      alert: "CRITICAL"
      
    - metric: "api_errors"
      threshold: 10  # per hour
      alert: "WARNING"
      
  performance_tracking:
    - metric: "daily_pnl"
      calculate: "end_of_day"
      
    - metric: "recommendation_count"
      aggregate: "hourly"
      
    - metric: "signal_quality"
      formula: "success_rate * avg_profit_factor"
      window: "30 days"
```

## Deployment Considerations

### Infrastructure Requirements

- **Compute**: Minimum 8 cores, 32GB RAM for NLP processing
- **Storage**: Time-series database for market data (InfluxDB/TimescaleDB)
- **Network**: Low-latency connections to data providers (<50ms)
- **Redundancy**: Hot failover with synchronized state
- **Monitoring**: Grafana dashboards with Prometheus metrics

### Security Measures

- API keys stored in secure vault (HashiCorp Vault)
- TLS encryption for all external communications
- Rate limiting on all endpoints
- Audit logging for all recommendations
- Regular security scans and dependency updates

## Future Enhancements

### Phase 2 Features

1. **Multi-Asset Expansion**
   - Crude oil and energy markets
   - Major equity indices
   - Cryptocurrency integration

2. **Advanced ML Models**
   - Transformer models for news analysis
   - LSTM for price prediction
   - Reinforcement learning for strategy optimization

3. **Social Sentiment Integration**
   - Reddit WSB sentiment tracking
   - Twitter sentiment aggregation
   - News comment analysis

4. **Automated Execution**
   - Direct broker API integration
   - Smart order routing
   - Automatic position management

### Phase 3 Features

1. **Multi-Strategy Framework**
   - Momentum strategies
   - Mean reversion strategies
   - Arbitrage detection

2. **Portfolio Optimization**
   - Dynamic asset allocation
   - Risk parity implementation
   - Correlation-based hedging

3. **Advanced Risk Management**
   - VaR calculations
   - Stress testing scenarios
   - Monte Carlo simulations

## Conclusion

The Trading Recommender Agent provides a comprehensive solution for monitoring geopolitical events and generating actionable trading recommendations for gold, silver, and EUR/USD markets. By combining real-time news analysis, historical pattern recognition, and adaptive learning systems, the agent delivers timely, high-confidence trading signals while continuously improving its accuracy through feedback loops.

The modular architecture ensures scalability and maintainability, while the standardized recommendation format enables both manual and automated trading execution. With proper implementation and monitoring, this system can provide a significant edge in navigating volatile markets driven by geopolitical events.