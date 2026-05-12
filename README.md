# 💊 Personalized Healthcare & Medicine Recommendation System

## 📋 Project Overview

The Personalized Recommendation System leverages Machine Learning to provide tailored healthcare suggestions based on user preferences, behaviors, and interactions. This comprehensive system combines disease prediction, medicine recommendations, and advanced filtering techniques to deliver personalized healthcare solutions.

---

## 🔐 Key Features

### 1. Data Collection & User Management
- **JWT Authentication & authorization** - Secure user signup/login with token-based access
- **Profile Management** - Customizable preferences & medical interests
- **Role-Based Access Control** - Three-tier access: Admin, User, Analyst
- **User Activity Tracking** - Comprehensive logging of user interactions

### 2. Data Processing & Analytics
- **Behavioral Pattern Analysis** - User activity tracking (clicks, searches, predictions)
- **Trend Detection** - Real-time popularity rankings of diseases & medicines
- **User Segmentation** - Grouping users based on health profiles & preferences

### 3. Advanced Recommendation Engine

#### Content-Based Filtering
```python
# Vectorization & Similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(medicine_descriptions)
similarities = cosine_similarity(tfidf_matrix)
```

#### Collaborative Filtering
```python
# SVD Algorithm Implementation
from surprise import Dataset, Reader, SVD
from surprise.model_selection import cross_validate

reader = Reader(rating_scale=(1, 5))
data = Dataset.load_from_df(ratings_df, reader)
model = SVD()
cross_validate(model, data, measures=['RMSE', 'MAE'], cv=5)
```

#### Hybrid Filtering System
```python
def hybrid_recommendation(user_id, item_id):
    """Combines content-based and collaborative filtering"""
    content_score = get_content_similarity(item_id)  # 60% weight
    collab_score = get_collaborative_score(user_id)  # 40% weight
    
    final_score = (content_score * 0.6) + (collab_score * 0.4)
    return get_top_recommendations(final_score, n=5)
```

#### Context-Aware & Sentiment Analysis
- **Time-based Adjustments** - Seasonal disease patterns
- **Location Awareness** - Regional health trends
- **Sentiment Integration** - User review analysis for better recommendations

### 4. Dashboard & Reporting
- **Interactive Analytics Dashboard** - Real-time user metrics visualization
- **Performance Tracking** - Algorithm efficiency & accuracy monitoring
- **Engagement Insights** - User engagement & conversion rate analysis
- **Health Metrics** - Blood pressure, cholesterol, activity level tracking

### 5. AI & Machine Learning Models
- **NLP Processing** - Textual review & feedback analysis
- **Deep Learning** - Neural networks for enhanced accuracy
- **Graph-Based Recommendations** - Knowledge graphs for associations
- **Reinforcement Learning** - Real-time adaptation to user interactions

### 6. Healthcare-Specific Components

#### Disease Prediction Model
```python
# Input Features
features = {
    'age': 35,
    'blood_pressure': 120,
    'glucose_level': 100,
    'heart_rate': 72,
    'fever': 1,
    'cough': 1,
    'fatigue': 0
}

# Output
prediction = {
    'diagnosis': 'Influenza',
    'confidence': 87.5,
    'risk_level': 'Medium'
}
```

#### Medicine Recommendation Model
```python
def recommend_medicine(diagnosis, patient_profile):
    """Suggests best medication based on diagnosis and patient profile"""
    # Content-based filtering
    medicine_similarity = cosine_similarity(diagnosis_vector, medicine_matrix)
    
    # Collaborative filtering
    user_based_recs = collaborative_model.predict(patient_id, medicine_id)
    
    # Combine for final recommendation
    return hybrid_recommend(diagnosis, patient_profile)
```

---

## 🔄 Platform Workflow

The MediCare platform follows a precise 4-step process to deliver accurate health insights:

1. **📋 Input Symptoms**: Users securely input their current symptoms and vitals (Age, Gender, Blood Pressure, etc.).
2. **🧠 ML Analysis**: Our ensemble model (Random Forest + Gradient Boosting) analyzes the data against known patterns.
3. **🔬 Symptom Check**: The system validates the prediction with a confidence score and risk level (Low/Medium/High).
4. **💊 Treatment Guide**: A personalized roadmap is generated, including medication advice and lifestyle recommendations.

---

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.11.9
- pip package manager
- Virtual environment (recommended)

### Installation

```bash
# Create and activate virtual environment
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the root directory:
```env
# --- Core Config ---
JWT_SECRET_KEY=your-super-secret-key-change-this

# --- Email Configuration (Required for Contact Form & Verification) ---
# Option A: Using Gmail (Requires App Password)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-16-character-app-password

# Option B: Using Resend (Recommended for Production)
RESEND_API_KEY=re_your_api_key_here

ADMIN_EMAIL=your-recipient-email@gmail.com
```

### 📧 Setting Up Emails
The system supports two ways to send emails (Contact Form & User Verification):

#### 🚀 Developer Debug Mode (Built-in)
If you are testing locally and haven't configured Resend/SMTP yet, or if delivery fails:
- The system will **automatically print the verification code to your terminal**.
- Look for the `🚀 DEVELOPER DEBUG` log in your console to grab the code.

#### 1. Gmail SMTP (Quick Start)
To use Gmail, you **cannot** use your regular password.
1. Enable **2-Step Verification** on your Google Account.
2. Go to [Google App Passwords](https://myaccount.google.com/apppasswords).
3. Generate a new app password for "MediCare".
4. Copy the 16-character code into `SMTP_PASSWORD` in your `.env`.

#### 2. Resend API (Professional / Reliable)
1. Create a free account at [Resend.com](https://resend.com).
2. Generate an API Key.
3. Paste it into `RESEND_API_KEY` in your `.env`.
*The system will automatically prioritize Resend if a key is provided.*

### Running the Application

The system is built on the **Reflex** framework. Follow these steps to initialize and launch:

```bash
# 1. Initialize the Database (Required for first run)
reflex db init

# 2. Run Database Migrations
reflex db migrate

# 3. Launch the Application
reflex run
```

- **Frontend**: `http://localhost:3000`
- **Backend API**: `http://localhost:8000`

---

## 📡 API Endpoints

### Authentication

#### User Signup
```bash
curl -X POST http://localhost:8000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@med.com",
    "password": "pass123",
    "name": "Test User"
  }'
```

#### User Login
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@med.com",
    "password": "pass123"
  }'
```

### Disease Prediction

```bash
# Requires JWT token from login
curl -X POST http://localhost:8000/api/predict/disease \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "fever": 1,
    "cough": 1,
    "fatigue": 0,
    "breathing": 0,
    "age": 35,
    "gender": 1,
    "bloodPressure": 1,
    "cholesterol": 1
  }'
```

### Recommendations

#### Content-Based
```bash
curl -X POST http://localhost:8000/api/recommend/content-based \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"query": "pain relief headache"}'
```

#### Collaborative Filtering
```bash
curl -X POST http://localhost:8000/api/recommend/collaborative \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1}'
```

#### Hybrid Recommendation
```bash
curl -X POST http://localhost:8000/api/recommend/hybrid \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"query": "pain relief headache", "user_id": 1}'
```

---

## 🔒 Security Configuration

- **CORS Protection**: Managed via Reflex configuration
- **JWT Encryption**: Secure token management using secret keys
- **Role-Based Access**: Adaptive `@rx.event` gating for route protection
- **Password Hashing**: Bcrypt-based secure password storage
- **Token Expiry**: Configurable session management via Reflex state

---

## 📊 Complete Pipeline

```mermaid
graph TD
    A[User Signup/Login] --> B[JWT Authentication]
    B --> C[Disease Prediction]
    B --> D[Medicine Recommendation]
    
    C --> E[ML Model Processing]
    E --> F[Disease Diagnosis]
    F --> G[Risk Assessment]
    
    D --> H[Content-Based Filtering]
    D --> I[Collaborative Filtering]
    H --> J[TF-IDF Vectorization]
    I --> K[SVD Algorithm]
    J --> L[Cosine Similarity]
    K --> M[User-Item Matrix]
    
    L --> N[Hybrid Recommendation]
    M --> N
    N --> O[Personalized Results]
    
    G --> P[User Dashboard]
    O --> P
    P --> Q[Analytics & Reporting]
```

### Pipeline Components:

1. **JWT Authentication** - Secure user signup/login with token management
2. **Disease Prediction** - ML-based diagnosis using Random Forest
3. **Content-Based Filtering** - TF-IDF vectorization with cosine similarity
4. **Collaborative Filtering** - SVD algorithm from Surprise library
5. **Hybrid Recommendations** - Combined approach with weighted scoring
6. **User Analytics Dashboard** - Activity tracking and engagement metrics
7. **Role-Based Access Control** - Admin, User, Analyst roles
8. **Sentiment Analysis** - Feedback processing for enhanced recommendations
9. **API Documentation** - Complete REST API with Swagger docs

---

## 🛠️ Technologies Used

| Category | Technologies |
|----------|-------------|
| **Backend** | Python 3.11+, Reflex (FastAPI) |
| **ML/DL** | Scikit-learn, scikit-surprise, Pandas, NLTK |
| **Database** | SQLite, PostgreSQL (optional) |
| **Authentication** | Reflex State + JWT Logic |
| **API** | RESTful, CORS |
| **Frontend** | Reflex Framework, Tailwind CSS, HTML5, JavaScript |
| **DevOps** | Git, Virtual Environment |

---

## 📈 Performance Metrics

| Model | Accuracy | Response Time |
|-------|----------|---------------|
| Disease Prediction | 95% | < 100ms |
| Content-Based | 87% | < 200ms |
| Collaborative | 82% | < 300ms |
| Hybrid | 91% | < 500ms |

---

## ⚠️ Medical Disclaimer

This AI-powered system is for informational purposes only and should NOT replace professional medical advice. Always consult healthcare providers for medical decisions.

---

## 📞 Support

- **Email**: support@medicare-ai.com
- **Documentation**: [API Docs](/docs)
- **Issues**: [GitHub Issues](https://github.com/Safae26/medicare-ai/issues)

---

## 📄 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

