# RecommendIQ — Complete Backend Architecture & File Responsibility Guide

# Project Overview

RecommendIQ is an AI-powered personalized student learning recommendation system integrated with a Telegram bot.

The system:

* tracks student behavior
* predicts academic performance using XGBoost
* generates personalized recommendations
* detects weak learning patterns
* provides adaptive learning paths

Frontend:

* Telegram Bot

Backend:

* Python

Database:

* JSON-based storage

Machine Learning:

* XGBoost + StandardScaler

---

# COMPLETE PROJECT STRUCTURE

```text
RecommendIQ/
│
├── main.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── bot/
├── database/
├── analytics/
├── ml/
├── models/
├── recommendation/
├── quizzes/
├── resources/
├── services/
├── scheduler/
├── utils/
├── tests/
└── docs/
```

---

# ROOT FILES

---

# main.py

## Responsibility

Main application entry point.

## Logic To Implement

* Initialize Telegram bot
* Register handlers
* Start polling
* Load environment variables
* Initialize schedulers
* Load ML models

## Important Functions

```python
start_bot()
register_handlers()
load_models()
initialize_scheduler()
```

## Connected Modules

* bot/
* services/
* ml/
* scheduler/

---

# config.py

## Responsibility

Store constants and configuration.

## Logic To Implement

```python
MIN_QUIZZES = 10
MAX_RECOMMENDATIONS = 5
MODEL_PATH = "models/xgboost_model.pkl"
```

## Stores

* thresholds
* file paths
* feature limits
* model configs
* recommendation settings

---

# requirements.txt

## Responsibility

Store Python dependencies.

## Important Libraries

```text
python-telegram-bot
xgboost
scikit-learn
pandas
numpy
python-dotenv
joblib
apscheduler
```

---

# .env

## Responsibility

Store sensitive environment variables.

## Stores

```env
BOT_TOKEN=YOUR_TOKEN
```

---

# BOT MODULE

```text
bot/
├── handlers/
├── keyboards/
├── messages/
└── utils/
```

---

# bot/handlers/

## Responsibility

Handle Telegram commands.

---

# start.py

## Command

/start

## Logic To Implement

* Register user
* Create default profile
* Send welcome message
* Initialize analytics profile

## Database Interaction

### Writes to:

* users.json
* activity_logs.json

---

# quiz.py

## Command

/quiz

## Logic To Implement

* Load quiz questions
* Start timer
* Evaluate answers
* Calculate quiz metrics
* Save attempt history
* Trigger recommendation engine

## Database Interaction

### Reads:

* quizzes.json

### Writes:

* quiz_history.json
* activity_logs.json

---

# recommend.py

## Command

/recommend

## Logic To Implement

* Check cold-start condition
* Generate ML prediction
* Map grade to tier
* Fetch personalized resources
* Return recommendations

## Database Interaction

### Reads:

* activity_logs.json
* recommendations.json
* weak_topics.json

---

# report.py

## Command

/report

## Logic To Implement

* Generate weekly report
* Calculate trends
* Create learning analytics summary

## Database Interaction

### Reads:

* quiz_history.json
* activity_logs.json

### Writes:

* reports.json

---

# roadmap.py

## Command

/roadmap

## Logic To Implement

* Detect skill level
* Generate structured learning roadmap
* Recommend next topics

## Database Interaction

### Reads:

* weak_topics.json
* recommendations.json

---

# streak.py

## Command

/streak

## Logic To Implement

* Calculate active learning streak
* Show streak analytics
* Trigger motivation messages

## Database Interaction

### Reads:

* streaks.json

### Writes:

* streaks.json

---

# help.py

## Command

/help

## Logic To Implement

* Display available commands
* Explain bot features

---

# bot/keyboards/

## Responsibility

Store Telegram button layouts.

---

# main_menu.py

## Logic To Implement

* Create persistent menu buttons
* Add navigation shortcuts

---

# quiz_buttons.py

## Logic To Implement

* Quiz answer options
* Next question buttons

---

# inline_buttons.py

## Logic To Implement

* Interactive inline recommendation buttons

---

# bot/messages/

## Responsibility

Store reusable bot messages.

---

# motivational.py

## Logic To Implement

* Store motivation messages
* Generate dynamic streak feedback

---

# cold_start.py

## Logic To Implement

* Explain cold-start system
* Inform user about personalization process

---

# predictions.py

## Logic To Implement

* Format ML prediction messages
* Show confidence scores

---

# reports.py

## Logic To Implement

* Generate formatted weekly reports

---

# DATABASE MODULE

```text
database/
├── users.json
├── quizzes.json
├── quiz_history.json
├── activity_logs.json
├── recommendations.json
├── weak_topics.json
├── streaks.json
└── reports.json
```

---

# users.json

## Stores

* user profile
* registration info
* quiz counts
* predicted grades

## Example Structure

```json
{
  "12345": {
    "name": "Deval",
    "quizzes_completed": 12,
    "predicted_grade": "B"
  }
}
```

---

# quizzes.json

## Stores

* quiz questions
* options
* answers
* difficulty
* topics

## Example Structure

```json
{
  "quiz_1": {
    "topic": "DBMS",
    "difficulty": "Intermediate"
  }
}
```

---

# quiz_history.json

## Stores

* quiz attempts
* timestamps
* time spent
* performance records

## Used By

* analytics/
* reports/
* ML pipeline

---

# activity_logs.json

## MOST IMPORTANT DATABASE FILE

## Stores Behavioral Features

### Engagement Features

* attempts per week
* retry rate
* active days

### Effort Features

* average quiz time
* consistency score

### Progression Features

* score improvement slope
* performance trend

## Used By

* analytics/
* ml/
* recommendation/

---

# recommendations.json

## Stores

* resource repository
* recommendation metadata
* learning resources

## Structure

```json
{
  "Tier1": [],
  "Tier2": []
}
```

---

# weak_topics.json

## Stores

* weak learning areas
* low-performing topics

## Used By

* recommendation engine
* roadmap generator

---

# streaks.json

## Stores

* streak count
* active learning days
* consistency streaks

---

# reports.json

## Stores

* weekly reports
* historical analytics
* trend summaries

---

# ANALYTICS MODULE

```text
analytics/
├── engagement_tracker.py
├── consistency_tracker.py
├── progression_tracker.py
├── burnout_detector.py
├── learning_style_detector.py
└── weak_topic_detector.py
```

---

# engagement_tracker.py

## Logic To Implement

Track:

* attempts/week
* retry rate
* active days

## Reads

* quiz_history.json

## Writes

* activity_logs.json

---

# consistency_tracker.py

## Logic To Implement

Calculate:

* learning consistency
* engagement regularity
* attendance stability

---

# progression_tracker.py

## Logic To Implement

Calculate:

* score improvement slope
* learning progression
* performance trend

Trend Types:

* improving
* decreasing
* plateau

---

# burnout_detector.py

## Logic To Implement

Detect:

* sudden engagement drop
* reduced learning time
* repeated failures

Return:

* burnout alerts

---

# learning_style_detector.py

## Logic To Implement

Classify:

* consistent learner
* fast learner
* struggling learner
* inactive learner

---

# weak_topic_detector.py

## Logic To Implement

Analyze:

* topic-wise failure patterns
* repeated weak subjects

Write to:

* weak_topics.json

---

# ML MODULE

```text
ml/
├── train_model.py
├── predict.py
├── preprocessing.py
├── feature_engineering.py
├── model_loader.py
└── evaluation.py
```

---

# train_model.py

## Logic To Implement

* train XGBoost classifier
* split dataset
* fit scaler
* save model

## Hyperparameters

```python
max_depth=6
learning_rate=0.1
n_estimators=100
```

---

# predict.py

## Logic To Implement

* load scaler
* preprocess features
* generate prediction
* calculate confidence score

---

# preprocessing.py

## Logic To Implement

Use:

```python
StandardScaler()
```

Convert:

* zero mean
* unit variance

---

# feature_engineering.py

## Logic To Implement

Generate ML features from:

* engagement metrics
* progression metrics
* effort metrics

---

# model_loader.py

## Logic To Implement

Load:

* scaler
* label encoder
* trained model

---

# evaluation.py

## Logic To Implement

Evaluate:

* accuracy
* confusion matrix
* precision
* recall

---

# MODELS MODULE

```text
models/
├── xgboost_model.pkl
├── scaler.pkl
└── label_encoder.pkl
```

## Responsibility

Store trained ML artifacts.

---

# RECOMMENDATION MODULE

```text
recommendation/
├── recommendation_engine.py
├── tier_mapper.py
├── resource_selector.py
├── cold_start_handler.py
└── roadmap_generator.py
```

---

# recommendation_engine.py

## Logic To Implement

Main recommendation pipeline:

```text
Prediction → Tier → Resources
```

---

# tier_mapper.py

## Logic To Implement

Map grades:

```text
A → Tier 5
B → Tier 4
C → Tier 3
D → Tier 2
E → Tier 1
```

---

# resource_selector.py

## Logic To Implement

Select:

* 3-5 resources
* personalized by topic
* personalized by difficulty

---

# cold_start_handler.py

## Logic To Implement

Condition:

```python
if quizzes_completed < 10:
```

Return:

* Tier 3 recommendations
* personalization warning

---

# roadmap_generator.py

## Logic To Implement

Generate:

* step-by-step learning path
* topic progression roadmap

---

# QUIZZES MODULE

```text
quizzes/
├── quiz_manager.py
├── question_loader.py
├── scoring.py
├── timer.py
└── validator.py
```

---

# quiz_manager.py

## Logic To Implement

Manage:

* quiz flow
* question sequence
* answer validation

---

# question_loader.py

## Logic To Implement

Load quiz questions from:

* quizzes.json

---

# scoring.py

## Logic To Implement

Calculate:

* score
* percentage
* accuracy

---

# timer.py

## Logic To Implement

Track:

* quiz duration
* question response time

---

# validator.py

## Logic To Implement

Validate:

* answers
* question format
* quiz structure

---

# RESOURCES MODULE

```text
resources/
├── tier1_foundational.json
├── tier2_beginner.json
├── tier3_intermediate.json
├── tier4_advanced.json
└── tier5_expert.json
```

## Responsibility

Store learning resources tier-wise.

---

# SERVICES MODULE

```text
services/
├── user_service.py
├── analytics_service.py
├── recommendation_service.py
├── prediction_service.py
├── quiz_service.py
└── report_service.py
```

---

# user_service.py

## Logic To Implement

* user registration
* profile updates
* quiz count management

---

# analytics_service.py

## Logic To Implement

Coordinate:

* engagement tracking
* progression analysis
* consistency analysis

---

# recommendation_service.py

## Logic To Implement

Coordinate:

* grade mapping
* resource generation
* roadmap generation

---

# prediction_service.py

## Logic To Implement

Coordinate:

* scaler
* prediction
* confidence score

---

# quiz_service.py

## Logic To Implement

Coordinate:

* quiz flow
* answer checking
* analytics updates

---

# report_service.py

## Logic To Implement

Generate:

* weekly reports
* progress summaries
* trend analysis

---

# SCHEDULER MODULE

```text
scheduler/
├── streak_scheduler.py
├── reminder_scheduler.py
└── weekly_report_scheduler.py
```

---

# streak_scheduler.py

## Logic To Implement

Send:

* streak reminders
* inactivity alerts

---

# reminder_scheduler.py

## Logic To Implement

Send:

* quiz reminders
* study reminders

---

# weekly_report_scheduler.py

## Logic To Implement

Automatically send:

* weekly analytics report

---

# UTILS MODULE

```text
utils/
├── json_manager.py
├── logger.py
├── validators.py
├── constants.py
├── helpers.py
└── date_utils.py
```

---

# json_manager.py

## MOST IMPORTANT UTILITY FILE

## Logic To Implement

Centralized JSON operations:

```python
read_json()
write_json()
update_json()
```

---

# logger.py

## Logic To Implement

Log:

* bot activity
* prediction errors
* system crashes

---

# validators.py

## Logic To Implement

Validate:

* quiz data
* user input
* recommendation structure

---

# constants.py

## Stores

* reusable constants
* grade mappings
* thresholds

---

# helpers.py

## Logic To Implement

Store reusable helper functions.

---

# date_utils.py

## Logic To Implement

Handle:

* timestamps
* weekly calculations
* streak calculations

---

# COMPLETE SYSTEM FLOW

```text
Telegram User
      ↓
Command Handler
      ↓
Service Layer
      ↓
Quiz Engine
      ↓
Analytics Engine
      ↓
Feature Engineering
      ↓
StandardScaler
      ↓
XGBoost Model
      ↓
Grade Prediction
      ↓
Tier Mapping
      ↓
Recommendation Engine
      ↓
JSON Database
      ↓
Telegram Response
```

---

# MASTER DEVELOPMENT ROADMAP

# Phase 1

Build:

* Telegram bot
* handlers
* JSON manager
* user registration

---

# Phase 2

Build:

* quiz engine
* timers
* scoring system
* analytics tracking

---

# Phase 3

Build:

* feature engineering
* scaler
* XGBoost model
* prediction engine

---

# Phase 4

Build:

* recommendation engine
* cold-start logic
* roadmap generation

---

# Phase 5

Build:

* streak system
* burnout detection
* weekly reports
* adaptive recommendations

---

# MASTER AI PROMPT FOR CODE GENERATION

```text
Build a production-level Telegram bot backend in Python for an AI-powered personalized student learning recommendation system called RecommendIQ.

Architecture Requirements:
- Modular backend architecture
- Telegram as frontend
- Python backend
- JSON database storage
- XGBoost machine learning integration
- StandardScaler preprocessing
- Rule-based recommendation engine
- Cold-start handling

Core Features:
1. Track behavioral learning analytics:
   - attempts per week
   - retry persistence
   - active learning days
   - average quiz time
   - engagement regularity
   - score improvement slope
   - performance trend

2. Implement machine learning pipeline:
   - XGBoost classifier
   - max_depth=6
   - learning_rate=0.1
   - n_estimators=100
   - StandardScaler preprocessing

3. Implement recommendation engine:
   - Grade-to-tier mapping
   - Tier 1 to Tier 5 resources
   - 3-5 personalized recommendations
   - adaptive difficulty handling

4. Implement cold-start system:
   - fewer than 10 quizzes
   - default Tier 3 recommendations
   - explain personalization limitation

5. Implement additional AI features:
   - burnout detection
   - weak topic analysis
   - learning style detection
   - weekly analytics reports
   - streak tracking

Code Requirements:
- Use clean architecture
- Separate handlers, services, analytics, ML, and recommendation layers
- Use reusable utility functions
- Use centralized JSON manager
- Add comments and docstrings
- Use scalable folder structure
- Use asynchronous Telegram bot handlers

Provide:
- complete backend implementation
- modular code
- JSON schemas
- ML training pipeline
- recommendation engine
- analytics engine
- Telegram command handlers
- scheduler system
- clean error handling
- production-ready architecture
```
